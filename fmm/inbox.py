"""Google Drive inbox for your own gameplay videos.

Put landscape videos (goal clips or full matches) in a Drive folder named "FMM Clips". Each build takes the
next unused highlight (up to 3 per full match, 1 per short clip) and turns it into a vertical Reel.
File-name hints set the title: "skill" -> INSANE SKILL!!, "save" -> WHAT A SAVE!!, "free kick" -> FREE KICK GOAL!!

    python -m fmm.inbox          -> list inbox videos and what's left to post
"""
import io, json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATE = ROOT / "content" / "clips_state.json"
CACHE = ROOT / "output" / "inbox"
FOLDER = "FMM Clips"
FOLDER_ID = "1amLGKSejdhgow-oMh0a-Dhru8ZbHKaMW"  # your clips folder (used before the name lookup)
TITLES = [("free kick", "FREE KICK GOAL!!"), ("freekick", "FREE KICK GOAL!!"), ("skill", "INSANE SKILL!!"),
          ("save", "WHAT A SAVE!!"), ("bicycle", "BICYCLE KICK!!"), ("header", "WHAT A HEADER!!"),
          ("long", "LONG SHOT GOAL!!"), ("comeback", "CRAZY COMEBACK!!")]


def drive():
    from googleapiclient.discovery import build
    from fmm import youtube
    return build("drive", "v3", credentials=youtube.creds(), cache_discovery=False)


def state():
    return json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {"files": {}}


def videos(d):
    fid = FOLDER_ID
    if not fid:
        q = f"name = '{FOLDER}' and mimeType = 'application/vnd.google-apps.folder' and trashed = false"
        folders = d.files().list(q=q, fields="files(id)").execute().get("files", [])
        if not folders:
            return []
        fid = folders[0]["id"]
    q = f"'{fid}' in parents and mimeType contains 'video/' and trashed = false"
    return d.files().list(q=q, orderBy="createdTime", fields="files(id,name,size,createdTime)",
                          pageSize=100).execute().get("files", [])


def scorer(file_name):
    """Player named in the file name (e.g. 'kane free kick.mp4'): highest-OVR confirmed card of him, or None."""
    import re, unicodedata
    from fmm import renderz, slots
    norm = lambda s: unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    fname = norm(Path(file_name).stem)
    db = json.loads(renderz.DB.read_text(encoding="utf-8"))["players"] if renderz.DB.exists() else {}
    ok = slots.confirmed_only({str(k): v for k, v in db.items()})
    hits = []
    for p in ok.values():
        n = norm(p.get("name"))
        parts = [n] + ([n.split()[-1]] if len(n.split()) > 1 else [])
        if any(len(x) >= 3 and re.search(rf"\b{re.escape(x)}\b", fname) for x in parts):
            hits.append(p)
    return max(hits, key=lambda p: ((p.get("ovr") or 0), len(p.get("name") or ""))) if hits else None


def scorer_card(file_name):
    """Card image of the player in the file name (built if needed) -> path or None."""
    from fmm import renderz, slots
    best = scorer(file_name)
    if not best:
        return None
    path = renderz.CARDS / f"{best['id']}.png"
    if path.exists():
        return str(path)
    try:
        from fmm import fmf
        fresh = {p["id"]: p for p in fmf.latest()}
        return slots.ensure_card(best, fresh)
    except Exception:
        return None


def ext(name):
    """File extension only if it looks like one ('My bad luck... anything?' has none) -> '.mp4' otherwise."""
    e = Path(name).suffix.lower()
    return e if e[1:].isalnum() and len(e) <= 5 else ".mp4"


def download(f):
    from googleapiclient.http import MediaIoBaseDownload
    CACHE.mkdir(parents=True, exist_ok=True)
    local = CACHE / f"{f['id']}{ext(f['name'])}"
    if not local.exists():
        with open(local, "wb") as out:
            dl = MediaIoBaseDownload(out, drive().files().get_media(fileId=f["id"]), chunksize=32 * 1024 * 1024)
            done = False
            while not done:
                _, done = dl.next_chunk()
    return local


def is_pack(name):
    n = name.lower()
    return n.startswith("pack") or "opening" in n  # e.g. "My bad luck while signature opening…"


def pack_video():
    """Newest pack-opening video ('pack ….mp4') not posted yet; if all are used, the least recently used one."""
    st = state()
    packs = [f for f in videos(drive()) if is_pack(f["name"])]
    if not packs:
        return None
    used = st.setdefault("packs", {})
    new = [f for f in packs if f["id"] not in used]
    f = new[-1] if new else min(packs, key=lambda f: used.get(f["id"], ""))
    return f, download(f)


def mark_pack(f):
    import datetime as dt
    st = state()
    st.setdefault("packs", {})[f["id"]] = dt.datetime.now().isoformat(timespec="minutes")
    STATE.write_text(json.dumps(st, indent=1, ensure_ascii=False), encoding="utf-8")


LONG_HOUR = 23  # BDT; owner 12 Dec: 5 PM UK, 6 PM Europe, 9 PM Dubai (long videos earn by country); was 18


def long_titles():
    """featured.json "long_titles": {"word in the Drive file name": "YouTube title"} (owner 11 Dec)."""
    return json.loads((ROOT / "content" / "featured.json").read_text(encoding="utf-8")).get("long_titles", {})


def is_long(f):
    """'long …' files, or full H2H recordings ('Random H2h', over 100 MB) the owner uploaded before the naming rule."""
    n = f["name"].lower()
    if any(k in n for k in long_titles()):  # owner 11 Dec: named challenge videos ("maguire" -> "I tried Maguire at ST")
        return True
    return n.startswith("long") or ("h2h" in n and int(f.get("size") or 0) > 100 * 2**20)


def post_long():
    """One full video a day to YouTube as a normal (long) video, for watch hours toward monetization.
    Drive files named 'long …' (e.g. 'long full match vs real madrid.mp4'), oldest first, each posted once."""
    import datetime as dt
    now = dt.datetime.now(dt.timezone(dt.timedelta(hours=6)))  # BDT
    now -= dt.timedelta(hours=2)  # 23:00-01:59 counts as one evening, so a run just after midnight still posts it
    if now.hour < LONG_HOUR - 2:
        return None
    st = state()
    done = st.setdefault("long", {})
    today = now.date().isoformat()
    if today in done.values():
        return None
    todo = [f for f in videos(drive()) if is_long(f) and done.get(f["id"], "redo") == "redo"]  # "redo" = post again
    todo.sort(key=lambda f: f.get("createdTime", ""), reverse=True)  # owner 16 Nov: newest upload first
    if not todo:
        return None
    f = todo[0]
    stem = Path(f["name"]).stem
    name = stem[4:].strip(" -_").title() if stem.lower().startswith("long") else ""
    name = name or "H2H Full Match Gameplay"
    nl = chr(10)
    # a numbered series ("FMM H2H #4") brings viewers back for the next one (RkReddy "#13", Vishy "Road to 132")
    n = sum(1 for v in done.values() if v != "redo") + 1
    # top H2H/pack videos (Vishy, RkReddy, De MYSTeRIO, Nov 2026) lead with OVR + player + a reaction, never "Gameplay #n"
    from fmm import facecam, goals as goalfinder
    local = download(f)
    times = facecam.goals_for(f["id"]) or goalfinder.find(local)  # owner 14 Dec: Gemini finds the goals
    goals = sum(1 for _, k in times if k == "scored")
    best = scorer(f["name"])
    who = f"{best['ovr']} {best['name'].split()[-1]}" if best else ""
    if who and goals >= 2:
        hook = f"{who} Scored {goals} in ONE H2H Game?! 😱"
    elif who:
        hook = f"{who} Is INSANE in H2H! 😱"
    elif goals >= 2:
        hook = f"{goals} Goals in ONE H2H Game?! 😱"
    else:
        hook = f"{name} 😱"
    fixed = next((t for k, t in long_titles().items() if k in f["name"].lower()), None)
    if fixed:  # owner 11 Dec: challenge title like RkReddy ("I tried Maldini at ST and.....")
        key = next(k for k in long_titles() if k in f["name"].lower())
        same = [g for g in videos(drive()) if key in g["name"].lower()]
        k = sum(1 for g in same if done.get(g["id"], "redo") != "redo") + 1
        hook = fixed if len(same) < 2 else f"{fixed.split(' and')[0]} (Part {k}) 😂"
        name = fixed
        thumb_text = fixed.split(" at ")[-1].upper() if " at " in fixed else who or fixed.upper()
    title = f"{hook} - FC Mobile"[:70]  # series number stays in the description, not the title
    thumb_text = thumb_text if fixed else (f"{goals} GOALS?!" if goals >= 2 else who or name).upper()
    # first 2 lines hook the scroller, then summary, links, then the words people actually search
    caption = (f"{title}{nl}{nl}"
               f"Watch how this one plays out in FC Mobile 26 🔥 Stay till the end.{nl}"
               f"Full gameplay with real tactics, skill moves and finishing you can copy in your own matches.{nl}{nl}"
               f"FMM H2H #{n}. In this video: {name} — full FC Mobile gameplay, H2H / VSA match, best formation and the cards I used.{nl}{nl}"
               f"🔔 Subscribe for daily FC Mobile cards, redeem codes and gameplay{nl}"
               f"📘 Facebook: https://www.facebook.com/61577183936749{nl}"
               f"📸 Instagram: https://www.instagram.com/fc_fmm/{nl}{nl}"
               f"FC Mobile gameplay, FC Mobile 26 H2H, EA Sports FC Mobile best formation, FC Mobile tips{nl}{nl}"
               "#FCMobile #FIFAMobile #EAFC #Gameplay #FMM")
    from fmm import youtube
    # owner rule: ATB facecam bottom-left (calm loops, goal reactions from content/long_goals.json); fails -> no upload
    local = facecam.add(local, local.with_name(local.stem + "_cam.mp4"), times)
    try:  # 16:9 MrBeast-style cover from a frame at 40%, the player's card if the name has one
        import subprocess
        from fmm import clips, thumb
        frame = local.with_name(local.stem + "_frame.png")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(clips.duration(local) * 0.4), "-i", str(local),
                        "-frames:v", "1", str(frame)])
        thumb.cover_wide(frame, thumb_text, local.with_name(local.stem + "_cover.jpg"), card=scorer_card(f["name"]),
                         face=thumb.face_for(n))
    except Exception as ex:
        print("long cover skipped:", str(ex)[:100])
    who_tag = (fixed.split("tried ")[-1].split(" at")[0].lower() if fixed else "")
    tags = [f"{who_tag} fc mobile", f"fc mobile {who_tag}", f"{who_tag} at st", "fc mobile challenge",
            "fc mobile gameplay", "fc mobile funny"] if who_tag else None  # Vishy-style keyword tags (11 Dec study)
    vid = youtube.upload(local, caption, short=False, tags=tags)[0]
    try:  # owner 16 Nov: full matches go in their playlist (search traffic -> watch hours)
        youtube.add_to_playlist(vid, "long")
    except Exception as ex:
        print("playlist skipped:", str(ex)[:100])
    try:  # same video to the Facebook Page (monetized: in-stream ads on 3+ min videos)
        from fmm import poster
        fb = poster.fb_video(local, caption.replace("Subscribe", "Follow"))
        cover = local.with_name(local.stem + "_cover.jpg")
        if cover.exists():
            poster.fb_thumbnail(fb, cover)
        poster.log({"kind": "long", "file": str(local), "type": "long", "youtube": vid, "facebook": fb})
    except Exception as ex:
        print("facebook long video skipped:", str(ex)[:150])
    # owner (15 Nov): NO Reels from H2H matches (the "Ronaldinho" highlight showed no goal of his). Long video only.
    done[f["id"]] = today
    STATE.write_text(json.dumps(st, indent=1, ensure_ascii=False), encoding="utf-8")
    return vid


REDO_IG = {"1TGQrniPnm5jje8kOyIfZEdUY_D3wex3r"}


def post_full():
    """Owner 6 Dec: Drive files named 'free …' / 'full …' go out WHOLE, once, with the calm ATB facecam:
    long video (YT + FB) and the same video as a vertical Reel (FB + IG + YT)."""
    import datetime as dt, subprocess
    from fmm import facecam, poster, youtube
    st = state()
    done = st.setdefault("full", {})
    lg = json.loads(poster.LOG.read_text(encoding="utf-8")) if poster.LOG.exists() else []
    on_ig = any(e.get("type") == "full" and e.get("instagram") for e in lg)
    for i in REDO_IG:  # 6 Dec: gems Reel missed Instagram (60 fps file); post it there once, until the log shows it
        if i in done and not on_ig:
            done[i] = "ig"
    todo = [f for f in videos(drive()) if f["name"].lower().startswith(("free", "full"))
            and done.get(f["id"], "ig") == "ig"]  # "ig" = Reel missed Instagram: post it there only
    if not todo:
        return None
    f = todo[0]
    ig_only = done.get(f["id"]) == "ig"
    title = Path(f["name"]).stem.strip()
    title = title[4:].strip(" -_") if title.lower().startswith("full") else title
    nl = chr(10)
    caption = (f"{title[:95]}{nl}{nl}Watch till the end and claim them before they're gone 🔥{nl}"
               f"🔔 Subscribe for daily FC Mobile codes, free rewards and cards{nl}{nl}"
               "#FCMobile #FIFAMobile #EAFC #FreeGems #FMM")
    local = download(f)
    local = facecam.add(local, local.with_name(local.stem + "_cam.mp4"), ())  # no goals -> calm ATB loops only
    done[f["id"]] = dt.datetime.now().isoformat(timespec="minutes")  # mark first: never posted twice
    STATE.write_text(json.dumps(st, indent=1, ensure_ascii=False), encoding="utf-8")
    vid = None
    if not ig_only:
        vid = youtube.upload(local, caption, short=False)[0]
        fb = poster.fb_video(local, caption.replace("Subscribe", "Follow"))
        poster.log({"kind": "long", "file": str(local), "type": "full", "youtube": vid, "facebook": fb})
    reel = local.with_name(local.stem + "_reel.mp4")  # whole video centred on a blurred 9:16 background
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(local), "-filter_complex",
                    "[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20[bg];"
                    "[0:v]scale=1080:-2[fg];[bg][fg]overlay=0:(H-h)/2,fps=30,format=yuv420p",
                    # IG rejected the 60 fps / ~20 Mbps version (6 Dec, ProcessingFailedError): 30 fps, capped bitrate
                    "-c:v", "libx264", "-profile:v", "high", "-crf", "21", "-maxrate", "8M", "-bufsize", "16M",
                    "-c:a", "aac", "-b:a", "128k", "-ar", "44100", "-movflags", "+faststart", str(reel)], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "3", "-i", str(reel), "-frames:v", "1",
                    str(reel.with_name(reel.stem + "_cover.jpg"))])
    poster.post("reel", reel, caption, "ig" if ig_only else "both", "full")
    return vid or "ig"


def meme_clip():
    """Download (once) a random meme clip from the Drive folder (files named 'meme ...') -> local path or None."""
    import random
    from googleapiclient.http import MediaIoBaseDownload
    d = drive()
    memes = [f for f in videos(d) if f["name"].lower().startswith("meme")]
    if not memes:
        return None
    f = random.choice(memes)
    CACHE.mkdir(parents=True, exist_ok=True)
    local = CACHE / f"meme_{f['id']}{ext(f['name'])}"
    if not local.exists():
        with open(local, "wb") as out:
            dl = MediaIoBaseDownload(out, d.files().get_media(fileId=f["id"]), chunksize=32 * 1024 * 1024)
            done = False
            while not done:
                _, done = dl.next_chunk()
    return local


def title_for(name, player=None):
    """On-screen title: player + moment ("KANE FREE KICK!!"), like the top Shorts. Short enough for one line."""
    n = name.lower()
    moment = next((t for k, t in TITLES if k in n), "WHAT A GOAL!!")
    who = (player or "").split()[-1].upper() if player else ""
    if who and moment != "WHAT A GOAL!!":
        short = moment.replace("INSANE ", "").replace("WHAT A ", "").replace(" GOAL!!", "!!")
        both = f"{who} {short}"
        return both if len(both) <= 18 else moment
    return f"{who} GOAL!!" if who and len(who) <= 10 else moment


def clip_hook(name, player=None):
    """Caption first line = YouTube title: "Kane Free Kick💀🥶" (player + moment + emoji, max 6 words)."""
    import re, unicodedata
    plain = unicodedata.normalize("NFKD", Path(name).stem).encode("ascii", "ignore").decode()
    words = re.sub(r"[^A-Za-z' ]", " ", plain).split()
    if player and 1 < len(words) <= 6:  # the owner's own words ("kane free kick") read best
        return " ".join(words).title() + "💀🥶"
    t = title_for(name, player).rstrip("!").title()
    return (t if player or t != "What A Goal" else "This Goal Was Unreal") + "💀🥶"


if __name__ == "__main__" and "selftest" in __import__("sys").argv:
    assert title_for("kane free kick.mp4", "Harry Kane") == "KANE FREE KICK!!"
    assert title_for("messi skill.mp4", "Lionel Messi") == "MESSI SKILL!!"
    assert title_for("ronaldo.mp4", "Cristiano Ronaldo") == "RONALDO GOAL!!"
    assert clip_hook("kane free kick.mp4", "Harry Kane") == "Kane Free Kick💀🥶"
    assert clip_hook("Rodríguez long shot.mp4", "James Rodríguez") == "Rodriguez Long Shot💀🥶"
    assert clip_hook("raw recording.mp4") == "This Goal Was Unreal💀🥶"
    print("inbox titles: ok")
    raise SystemExit


def next_clip():
    """Make the next Reel from the inbox -> (mp4_path, title, file_name) or None."""
    from googleapiclient.http import MediaIoBaseDownload
    from fmm import clips
    d = drive()
    st = state()
    for f in videos(d):
        if f["name"].lower().startswith(("meme", "long", "free", "full")) or is_pack(f["name"]) or is_long(f)                 or "h2h" in f["name"].lower():  # memes -> EA Logic, packs -> pack Reels; owner 15 Nov: never Reels of H2H
            continue
        rec = st["files"].setdefault(f["id"], {"name": f["name"], "used": 0, "total": None})
        if rec["total"] is not None and rec["used"] >= rec["total"]:
            continue
        CACHE.mkdir(parents=True, exist_ok=True)
        local = CACHE / f"{f['id']}{ext(f['name'])}"
        if not local.exists():
            with open(local, "wb") as out:
                dl = MediaIoBaseDownload(out, d.files().get_media(fileId=f["id"]), chunksize=32 * 1024 * 1024)
                done = False
                while not done:
                    _, done = dl.next_chunk()
        if clips.duration(local) > 40:  # owner 18 Nov: loudest moments of full matches were kick-off/half/full-time whistles
            rec.update(total=0, note="full recording: no auto Reels, only owner-cut goal clips (<=40 s)")
            STATE.write_text(json.dumps(st, indent=1, ensure_ascii=False), encoding="utf-8")
            continue
        rec["total"] = len(clips.peaks(local))
        if rec["used"] >= rec["total"]:
            continue
        who = scorer(f["name"])
        title = title_for(f["name"], who and who.get("name"))
        card = scorer_card(f["name"])
        print("scorer card:", card or "none found in file name")
        mp4 = clips.make(local, title, rec["used"], sub="FOLLOW FOR DAILY FC MOBILE", card=card)
        rec["used"] += 1
        STATE.write_text(json.dumps(st, indent=1, ensure_ascii=False), encoding="utf-8")
        return mp4, clip_hook(f["name"], who and who.get("name")), f["name"]
    return None


if __name__ == "__main__":
    d = drive()
    st = state()
    vs = videos(d)
    print(f'"{FOLDER}": {len(vs)} videos')
    for f in vs:
        r = st["files"].get(f["id"], {})
        print(f"  {f['name']}  used {r.get('used', 0)}/{r.get('total', '?')}")
