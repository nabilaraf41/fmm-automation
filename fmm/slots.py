"""The 4 daily FMM posting slots (Bangladesh time).

    python -m fmm.slots build <slot>   -> 30 min before: check RenderZ, pick + render content into output/slot/
    python -m fmm.slots post           -> at slot time: publish output/slot/ to FB + IG (+ YouTube for Reels)

Slots (BDT): 0700 (USA evening) · 1300 (Asia lunch) · 1600 · 2200 (BD/India + niche peak; was 21:00 until 26 Nov). 19:00 dropped 23 Dec (worst slot)
New cards are featured first (newest/highest OVR); with nothing new, slots fall back to card battles,
tier lists and countdowns built from the latest cards.
"""
import datetime as dt, json, re, shutil, subprocess, sys
from pathlib import Path

from fmm import renderz, review as rv, toty

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "output" / "slot"
STATE = ROOT / "content" / "featured.json"
SLOTS = {"0700": "photo", "1300": "photo", "1600": "photo", "2200": "photo"}  # FC Mobile is biggest in South/SE Asia; 07:00 keeps one high-pay US slot
VERDICT_COLOR = {"MUST BUY": (0, 200, 83), "WORTH IT": (255, 215, 0), "SITUATIONAL": (255, 152, 0), "SKIP": (225, 6, 44)}


def load_state():
    return json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {"featured": [], "history": []}


_TRENDS = {}


def confirmed_only(cards):
    """Cross-check rule: use a card only if its program is confirmed by a second source
    (FC Mobile creators' YouTube videos from the last 48h) and not on the manual hold list."""
    from fmm import trends
    if "t" not in _TRENDS:
        try:
            _TRENDS["t"] = trends.run()
        except Exception as ex:
            print("cross-check unavailable, using last saved trends:", str(ex)[:80])
            _TRENDS["t"] = trends.load()
    seen = _TRENDS["t"].get("programs_seen", [])
    st = load_state()
    hold, verified = set(st.get("hold_programs", [])), set(st.get("confirmed_programs", []))
    keep, held = {}, set()
    for k, p in cards.items():
        prog = (p.get("program") or "").replace("PROGRAM_", "")
        if prog in hold or (prog not in verified and not trends.program_confirmed(prog, seen)):
            held.add(prog)
        else:
            keep[k] = p
    if held:
        print("held back (not confirmed by a 2nd source yet):", sorted(held))
    return keep


def latest_players():
    """Fresh list from RenderZ when reachable; otherwise (cloud is blocked by RenderZ) the cards
    your PC already collected into the repo: players_db.json + assets/cards/rz/*.png."""
    made = []
    try:
        made = renderz.run()
        page = renderz.fetch(renderz.LIST_URL).decode("utf-8", "ignore")
        fresh = {str(p["id"]): p for p in (renderz.slim(x) for x in renderz.extract_array(page))}
        # RenderZ is an independent 2nd source: whatever it lists counts as verified
        st = load_state()
        progs = {(p.get("program") or "").replace("PROGRAM_", "") for p in fresh.values()} - {""}
        st["confirmed_programs"] = sorted(set(st.get("confirmed_programs", [])) | progs)
        STATE.write_text(json.dumps(st, indent=1, ensure_ascii=False), encoding="utf-8")
    except Exception as ex:
        print("RenderZ not reachable here:", str(ex)[:80])
        fresh = None
    db = json.loads(renderz.DB.read_text(encoding="utf-8"))["players"] if renderz.DB.exists() else {}
    if fresh is None:  # cloud: fcmobileforum.com allows it
        try:
            from fmm import fmf
            fresh = {p["id"]: p for p in fmf.latest()}  # all listed; held programs are filtered out below
            for pid, p in fresh.items():
                db.setdefault(pid, {k: v for k, v in p.items() if not k.startswith("img_")})
            renderz.DB.write_text(json.dumps({"players": db}, ensure_ascii=False, indent=0), encoding="utf-8")
            print(f"fcmobileforum: {len(fresh)} latest cards")
            fresh = confirmed_only(fresh)
        except Exception as ex:
            print("fcmobileforum not reachable, using collected cards:", str(ex)[:80])
    fresh = confirmed_only(fresh) if fresh is not None else None
    if fresh is None:
        recent = sorted(db.values(), key=lambda p: p.get("added") or "", reverse=True)
        fresh = {str(p["id"]): p for p in recent if (renderz.CARDS / f"{p['id']}.png").exists()}
        fresh = confirmed_only(dict(list(fresh.items())[:40]))
    # one entry per card: the forum lists some cards several times under different ids
    uniq, keys = {}, set()
    for k, p in fresh.items():
        key = f"{p.get('name')}|{p.get('ovr')}|{p.get('pos')}"
        if key not in keys:
            keys.add(key); uniq[k] = p
    return uniq, db, made


PROGRAM_NAMES = {"WW": "Winter Wonders", "BD": "Ballon d'Or", "TOTW": "Team of the Week", "ICONS": "Icons", "HEROS": "Heroes",
                 "HOFS": "Hall of Fame", "TOTY": "TOTY", "TOTS": "TOTS", "UCL": "Champions League",
                 "SCR": "Scream Team", "MLS": "MLS", "TWG": "World's Game", "OUTSTANDING": "Outstanding",
                 "ANN": "Anniversary", "CHAMPIONS": "Champions", "NUMERO": "Numero Uno", "SIG": "Signature"}


def program_name(code):
    import re as _re
    c = _re.sub(r"^(PROGRAM_?|PROGRAMNAME_?)", "", code or "", flags=_re.I).upper()
    fam = _re.sub(r"\d+$", "", c)
    name = next((v for k, v in PROGRAM_NAMES.items() if fam.startswith(k)), None)
    return name or (fam.replace("_", " ").title() if len(fam) > 3 else "New")  # 15 Dec: "SS27" posted as "Ss card"


def ensure_card(p, fresh):
    """Card image path for a player; builds it from RenderZ if we don't have it yet."""
    path = renderz.CARDS / f"{p['id']}.png"
    if not path.exists():
        src = fresh.get(str(p["id"]))
        if not src or not src.get("img_bg"):
            return None
        renderz.CARDS.mkdir(parents=True, exist_ok=True)
        if src.get("source") == "fcmobileforum":
            from fmm import fmf
            fmf.build_card(src).save(path)
        else:
            renderz.build_card(src).save(path)
    return str(path)


def trend_boost():
    """Player names trending on YouTube right now -> mention counts (refreshed before every build)."""
    try:
        from fmm import trends
        t = _TRENDS.get("t") or trends.run()
        print("trending:", t["topics"][:4], t["players"][:5])
        return {n.lower(): c for n, c in t["players"]}
    except Exception as ex:
        print("trend check skipped:", str(ex)[:100])
        return {}


_SLOT = {"v": None}


def slot_now():
    return _SLOT["v"]


# owner's Top 10 series: each stat for its positions, then all those positions combined ("ALL"); one post a day
SERIES_START = dt.date(2026, 11, 3)
SERIES = [(s, p) for s, ps in [("SHO", "ST RW LW CAM"), ("DRI", "ST RW LW CAM LM RM"), ("PAC", "ST RW LW CAM LM RM"),
                               ("PAS", "CM CAM CDM"), ("DEF", "RB CB LB"), ("PHY", "RB CB LB")]
          for p in ps.split() + ["ALL " + ps]]
STAT_NAME = {"SHO": "Shooting", "DRI": "Dribbling", "PAC": "Pace", "PAS": "Passing", "DEF": "Defending", "PHY": "Physical",
             "PS_TRICKSTER": "Trickster", "PS_SPEED_DRIBBLER": "Speed Dribbler",  # PlayStyle lists (short: title fits)
             "PS_CLINICAL_FINISHER": "Finisher", "PS_FINESSE_SHOT": "Finesse Shot",
             "PS_POWER_SHOT": "Power Shot", "PS_ACCELERATOR": "Accelerator",
             "AGI": "Agility", "BAL": "Balance", "FIN": "Finishing", "CUR": "Curve", "LSA": "Long Shots", "SPD": "Sprint Speed"}


# owner (10 Nov): 2nd daily Top 10 at 07:00 (Top 10 was 28-32k views vs 5k for the next format); the lists that
# went viral (Dribbling ST/RW) and other skill/speed lists people argue about, never the same as 19:00
POPULAR = [("DRI", "LW"), ("PAC", "ST"), ("DRI", "CAM"), ("PAC", "RW"), ("SHO", "CAM"), ("PAC", "LW"), ("DRI", "CM"),
           ("PAC", "CB"), ("SHO", "ST"), ("DRI", "ALL ST RW LW CAM"), ("PAC", "ALL ST RW LW CAM"), ("PAS", "CM"),
           ("DEF", "CB"), ("PHY", "ST"), ("AGI", "ALL ST RW LW CAM"), ("DRI", "ICONS ST RW LW CAM"),
           ("BAL", "ALL ST RW LW CAM"), ("FIN", "ST"), ("CUR", "ALL ST RW LW CAM CM"), ("DRI", "RW"),
           ("PS_TRICKSTER", "ANY"), ("PS_CLINICAL_FINISHER", "ANY"), ("PS_SPEED_DRIBBLER", "ANY"),
           ("PS_FINESSE_SHOT", "ANY"), ("PS_POWER_SHOT", "ANY"), ("PS_ACCELERATOR", "ANY"),
           ("SPD", "ALL ST RW LW"), ("LSA", "ALL ST CAM CM"), ("DRI", "ICONS CM CAM CDM"), ("PAC", "ICONS ST RW LW")]


def part_no(state, key):  # owner 9 Dec: numbered series -> people follow for the next part
    n = state.setdefault("series_no", {}).get(key, 0) + 1
    state["series_no"][key] = n
    return n


def series_today():
    i = (dt.date.today() - SERIES_START).days
    # fixed position per day (filtering first shifted the list: same post twice); 22:00 runs half the list away from
    # 07:00, so the same list is never closer than 15 days; other slots only get here as a flop's replacement
    return POPULAR[(i + {"0700": 0, "2200": 15}.get(slot_now(), 8)) % len(POPULAR)]


def weak_reel(p, this_week, heat):
    """Owner: skip a Reel slot when there's nothing strong (top channels post 1-3 strong Reels, not filler).
    p = the card a review Reel would show (weak: not from this week, not trending, not a focus player);
    p = None for countdown / tier list (weak: fewer than 3 new cards this week). Photo slots never skip."""
    if p is not None:
        return p not in this_week and heat(p) <= 0
    return len(this_week) < 3


def pick(kind, fresh, db, state):
    """The slot's post; a format with 3 flops in a row (growth.flops, weekly) is replaced by the stat Top 10."""
    from fmm import cardwall, formation  # here, not at the top: formation -> edits -> slots
    got = _pick(kind, fresh, db, state)
    forced = state.get("force", {}).get(f"{dt.date.today().isoformat()}-{slot_now()}") or toty.due(f"{dt.date.today().isoformat()}-{slot_now()}") or formation.PLAN.get(f"{dt.date.today().isoformat()}-{slot_now()}") or cardwall.PLAN.get(f"{dt.date.today().isoformat()}-{slot_now()}")
    if not forced and got[0] != "statrank" and got[0] in (state.get("flops") or "").split(","):
        print(got[0], "dropped after 3 flops: Top 10 instead")
        return "statrank", list(fresh.values()), got[2]
    return got


def _pick(kind, fresh, db, state):
    from fmm import cardwall, formation
    pool = list(db.values())
    hot = trend_boost()
    from fmm.versions import FOCUS  # CR7, Messi, Neymar, Kane, BD & Indian players: always near the front
    heat = lambda p: hot.get((p.get("name") or "").lower(), 0) + \
        (5 if any(f in (p.get("name") or "").lower() for f in FOCUS) else 0)
    key = lambda p: f"{p.get('name')}|{p.get('ovr')}|{p.get('pos')}"  # same card on RenderZ and the forum
    done = set(state["featured"])
    unfeatured = sorted([p for p in fresh.values() if str(p["id"]) not in done and key(p) not in done],
                        key=lambda p: (heat(p), p.get("added") or "", p.get("ovr") or 0), reverse=True)
    weekday = dt.datetime.now().weekday()
    week_ago = (dt.datetime.now(dt.UTC) - dt.timedelta(days=7)).strftime("%Y-%m-%dT%H:%M:%S")
    this_week = [p for p in fresh.values() if (p.get("added") or "") >= week_ago]
    # one-off override for one dated slot, e.g. {"2026-11-05-0700": "countdown"}: applies once, nothing to delete
    # (state saves merge and can't remove keys, so an undated override would repeat every day)
    force = state.get("force", {}).get(f"{dt.date.today().isoformat()}-{slot_now()}")
    if force is None and f"{dt.date.today().isoformat()}-{slot_now()}" in formation.PLAN:  # 25 Dec: H2H / VSA / Manager Mode formation Reels
        return "formation", list(fresh.values()), pool
    if force is None and f"{dt.date.today().isoformat()}-{slot_now()}" in cardwall.PLAN:  # 2 Jan: full-width card list test
        return "cardwall", list(fresh.values()), pool
    if force is None and toty.due(f"{dt.date.today().isoformat()}-{slot_now()}"):  # 25 Dec: TOTY vote days
        return "choose", list(fresh.values()), pool
    if force in ("countdown", "tierlist") and this_week:
        return force, sorted(this_week, key=lambda p: (p.get("ovr") or 0, heat(p)), reverse=True)[:8], pool
    if str(force).startswith("worth:"):  # owner 17 Dec: "worth:WW27" = Is the <event> worth it? for that program's cards
        from fmm import cardstats
        prog = force.split(":", 1)[1]
        return "worth", [c for c in confirmed_only({c["id"]: c for c in cardstats.load()}).values() if c.get("program") == prog], pool
    wk_unf = sorted([p for p in unfeatured if p in this_week], key=lambda p: (heat(p), p.get("ovr") or 0), reverse=True)
    unfeatured = wk_unf or unfeatured  # this week's cards first: trending, then highest OVR
    if kind == "photo":  # photo slots rotate formats; the "review" turn reviews the next new card
        if force == "goat":  # one-off CR7 vs Messi (owner's request), best confirmed card of each
            from fmm import cardstats
            cards = list(confirmed_only({c["id"]: c for c in cardstats.load()}).values())
            best = lambda n: max([c for c in cards if c["name"] == n], key=lambda c: c["ovr"])
            return "goat", [best("C. Ronaldo"), best("Messi")], pool
        if slot_now() == "2200" and force is None and weekday == 0:  # 30 Nov stats: line-ups 17k vs Top 10 2.7k
            return "frontthree", list(fresh.values()), pool
        if (slot_now() == "0700" and force is None and weekday in (0, 2, 5)) or force == "podium":  # owner 18 Dec: Top 3 podium (idea from fc_highlightss) Mon/Wed/Sat 07:00
            return "podium", list(fresh.values()), pool
        if slot_now() == "0700" and force is None and weekday == 3:  # owner 17 Dec: Thu 07:00 "Which player will you take?" from the 122+ pool
            return "choose", list(fresh.values()), pool
        if slot_now() in ("0700", "2200") and force is None:  # owner 23 Dec: 22:00 = best formats (stat Top 10 ~2,000 views) instead of the weakest stop game
            return "statrank", list(fresh.values()), pool
        if slot_now() == "1600" and force is None and weekday == 6:  # 22 Nov upgrade: Sun 17:00 = Legends vs Legends
            return "legends", list(fresh.values()), pool
        if force in ("prime", "real") or (slot_now() == "1600" and force is None and weekday in (4, 5)):  # owner 22 Dec: Fri "Prime ..." edit, Sat card vs real life (1 each a week)
            return force or ("prime" if weekday == 4 else "real"), list(fresh.values()), pool
        if slot_now() == "1600" and force is None and weekday == 1:  # owner 3 Dec: numbered VS series
            return "vs", list(fresh.values()), pool
        if slot_now() == "1600" and force is None and weekday in (2, 3):  # owner 11 Dec: Wed + Sat "best ___ ever?" legend duel (was Guess); Thu too since 17 Dec (Choose 1 moved to 07:00)
            return "legendvs", list(fresh.values()), pool
        elif slot_now() == "1600":  # owner: daily "Choose 1" at 17:00
            return "choose", list(fresh.values()), pool
        if slot_now() == "1300" and force is None and weekday == 4:  # owner 16 Nov: Fri = Shard Guide carousel
            return "shardguide", list(fresh.values()), pool
        if slot_now() == "1300" and force is None and weekday == 6:  # owner 14 Dec: Sun = cheap beasts guide (guides 10.7k IG views vs XI 2.1k)
            return "shardguide", list(fresh.values()), pool
        if slot_now() == "1300" and force is None and weekday in (0, 3):  # owner 17 Dec: back four was the weakest 13:00 post (809 YT / 674 IG) -> Shard Guide, the best (4,751 IG)
            return "shardguide", list(fresh.values()), pool
        if slot_now() == "1300" and force is None and weekday in (2, 5):  # owner 21 Nov: Wed + Sat = "Which one is the best attack?" (2 a week)
            return "attacks", list(fresh.values()), pool
        if slot_now() == "1300" and force is None and weekday == 1:  # owner 16 Nov: Tue = Best XI by a stat (pitch)
            return "shardguide", list(fresh.values()), pool  # owner 12 Dec: best Instagram post (7k views) -> 2 a week; Front Three stays Mon 19:00
        if slot_now() == "1300" and (str(force).startswith("xi") or (force is None and weekday != 1)):  # Budget XI Thu-Mon + Wed full lineup
            return "xi", list(fresh.values()), pool
        ROT = ["review_post", "rank10", "versus", "compare4", "rate", "ubsl", "meme"]  # 22 Dec: pick3 + gem dropped; 9 Dec: ubsl replaced "worth" (weakest, 208)
        n = state.get("photo_n", 0)
        state["photo_n"] = n + 1
        ROT = [r for r in ROT if r != state.get("drop")] + [state["boost"]] * 2 if state.get("boost") else             [r for r in ROT if r != state.get("drop")]  # weekly growth loop: more of the best format, none of the worst
        rot = force if force in ROT else ROT[n % len(ROT)]  # a dated override takes this turn's place (a swap)
        if rot == "review_post":
            if unfeatured:
                return "review_post", [unfeatured[0]], pool
            rot = "versus"
        unfeatured = []  # fall through to the format below
        forced_rot = rot
    else:
        forced_rot = None
    if kind == "reel" and not force and slot_now() == "2200":  # 22 Nov upgrade: stop game every night (best YT Short)
        return "stopgame", sorted((this_week or list(fresh.values())), key=lambda x: -(x.get("ovr") or 0))[:24], pool
    if unfeatured:
        p = unfeatured[0]
        if kind == "reel" and not force and slot_now() == "2200" and weekday in (4, 5) and this_week:
            # owner (11 Nov): Fri + Sat after the Thursday drop people search the new cards -> stop game with a new card
            return "stopgame", sorted(fresh.values(), key=lambda x: -(x.get("ovr") or 0))[:24], pool
        if kind == "reel" and not force and weak_reel(p, this_week, heat):
            return "skip", [], pool
        return ("review_reel" if kind == "reel" else "review_post"), [p], pool
    base_set = this_week if len(this_week) >= 5 else list(fresh.values())
    latest = sorted(base_set, key=lambda p: (heat(p), p.get("ovr") or 0), reverse=True)
    if kind == "reel":
        if not force and weak_reel(None, this_week, heat):
            return "skip", [], pool
        return ("tierlist" if weekday % 2 else "countdown"), latest[:8], pool
    rot = forced_rot or "versus"
    if rot in ("xi", "gem", "worth", "meme", "compare4", "pick3", "rank10", "ubsl"):
        return rot, latest, pool
    if rot == "versus":
        return "versus", next_pair(latest, state, pool), pool
    if rot != "versus":
        used = set(state.get("used_photo", []))
        cand = [p for p in latest if str(p["id"]) not in used] or latest
        return rot, [cand[0]], pool
    by_group = {}
    for p in latest:
        by_group.setdefault(rv.group(p["pos"]), []).append(p)
    pair = max(by_group.values(), key=len)[:2]
    return "versus", pair, pool


GAMEPLAY_REELS = False  # owner 19 Nov: "goal reels are shitty, stop them" -> back on only when he says so


def build_from_inbox(slot):
    """Any slot: your own gameplay from the Drive clips folder, when there is any."""
    try:
        from fmm import inbox
        got = inbox.next_clip()
    except Exception as ex:
        print("clips inbox skipped:", str(ex)[:120])
        return False
    if not got:
        return False
    mp4, hook, src = got
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    shutil.copy(mp4, OUT / "slot.mp4")
    from fmm import atb, motion
    cover = Path(mp4).with_name(Path(mp4).stem + "_cover.jpg")
    if cover.exists():
        shutil.copy(cover, OUT / "slot_cover.jpg")
        motion.lead_with_cover(OUT / "slot.mp4", cover)  # payoff (goal frame + title) in frame 0
    atb.box(OUT / "slot.mp4", src)  # reaction video: owner's recording + ATB reacting
    # evergreen Shorts are titled like "Prime Ronaldo Free Kick💀🥶": player + moment + emoji (inbox.clip_hook)
    caption = (f"{hook}\n\nWould you have scored this? Rate it 1–10 👇\n\n"
               "Follow FMM for daily FC Mobile goals, cards & codes 🔔\n\n"
               "#FCMobile #FIFAMobile #EAFC #FCMobileGoals #Gaming #FMM")
    (OUT / "caption.txt").write_text(caption, encoding="utf-8")
    (OUT / "manifest.json").write_text(json.dumps({"slot": slot, "kind": "reel", "type": "clip",
                                                   "media": "slot.mp4", "source": src}, indent=1), encoding="utf-8")
    print("built clip from", src)
    return True


PACK_CAPTION = ROOT / "content" / "pack_caption.txt"


def build_pack(got=None, title=None, caption=None):
    """Pack-opening Reel from a Drive video named 'pack ….mp4' (e.g. 'pack opening ronaldo.mp4' -> title + card)."""
    try:
        from fmm import inbox, clips, sfx, thumb, atb
        got = got or inbox.pack_video()
        if not got:
            return False
        f, src = got
        stem = Path(f["name"]).stem.lower()
        # "Madrid Pack Opening 2, got Bellingham" -> who = "bellingham" (the packed player is after "got")
        who = stem.split(" got ", 1)[1] if " got " in stem else stem.replace("pack opening", "").replace("pack", "")
        who = re.sub(r"[^a-z' ]", " ", who).strip()
        if len(who.split()) > 3:  # a sentence ("...never got any players from here"), not a player name
            who = ""
        title = title or (f"I PACKED {who.upper()}!!" if who else "PACK OPENING!!")
        card = None  # never a database card: its version may differ from the one actually packed (123 vs 120 Mbappe)
        if OUT.exists():
            shutil.rmtree(OUT)
        OUT.mkdir(parents=True)
        # owner layout: his Flow reaction clip big on top (0-760 px = 40%), title under it, pack recording below
        ov = clips.overlay_png(title, "PACK OPENING TRICK IN CAPTION", OUT / "ov.png", card, title_y=790)
        top = atb.clip(f["name"], pool="pack")  # pack reactions keep ATB's voice
        if not top:  # owner layout needs ATB on top: no clip -> no pack Reel
            raise RuntimeError("no ATB pack clip in assets/atb_pack")
        full = clips.duration(src)
        # owner: never cut before the player reveal. The loudest moment is often the pack opening, not the
        # reveal, so always run to the END of the recording (reveal + card on screen), max 58 s for Reels.
        start = max(0.0, full - 58)
        dur = full - start
        # exact cuts studied by hand (content/pack_trims.json: drive id -> [start, end] seconds):
        # pack opens -> animation -> cards reveal -> pick -> final card; menus/shop screens cut out
        trims = ROOT / "content" / "pack_trims.json"
        cut = json.loads(trims.read_text(encoding="utf-8")).get(f["id"]) if trims.exists() else None
        if cut:
            start, dur = float(cut[0]), min(float(cut[1]), full) - float(cut[0])
            full = start + dur
        lv = [x for x in clips.loudness(src) if x[0] >= start]
        reveal = (max(lv, key=lambda x: x[1])[0] if lv else full * 0.8) - start  # sfx hit only
        sfx.build()
        ms = int(max(0.0, reveal - 0.2) * 1000)
        vf = ("[0:v]split=2[a][b];[a]scale=-2:1920,crop=1080:1920,boxblur=25:2,eq=brightness=-0.15:saturation=1.3[bg];"
              f"[b]scale=1080:-2:flags=lanczos,{clips.LOOK}[fg];[bg][fg]overlay=(W-w)/2:1000[base0];"
              + ("[5:v]scale=1350:760,crop=1080:760,fps=30[t];[base0][t]overlay=0:0:shortest=0[base];" if top else "[base0]null[base];")
              + "[base][1:v]overlay=0:0,format=yuv420p[v]")
        has_voice = top and subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index",
                                            "-of", "csv=p=0", str(top)], capture_output=True, text=True).stdout.strip()
        game = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index",
                               "-of", "csv=p=0", str(src)], capture_output=True, text=True).stdout.strip()
        voice = f"[6:a]atrim=0:{atb.secs(top)},asetpts=PTS-STARTPTS,volume=1.0,apad[vo];" if has_voice else ""
        ins = ("[g]" if game else "") + "[r][i][s]" + ("[vo]" if has_voice else "")
        af = (("[0:a]volume=0.5[g];" if game else "") + f"[2:a]volume=0.6[r];[3:a]adelay={ms}|{ms}[i];[4:a]adelay={ms}|{ms}[s];{voice}"
              f"{ins}amix=inputs={ins.count('[')}:normalize=0,apad,atrim=0:{dur:.2f},loudnorm=I=-18:TP=-1.5[a]")
        r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{start:.2f}", "-i", str(src), "-i", str(ov), "-i", str(sfx.OUT / "riser.wav"),
                            "-i", str(sfx.OUT / "impact.wav"), "-i", str(sfx.OUT / "sparkle.wav"),
                            *(["-stream_loop", "-1", "-an", "-i", str(top), "-i", str(top)] if top else []),
                            "-filter_complex", vf + ";" + af, "-map", "[v]", "-map", "[a]", "-t", f"{dur:.2f}", "-r", "30",
                            "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-c:a", "aac", "-b:a", "160k",
                            "-movflags", "+faststart", str(OUT / "slot.mp4")], capture_output=True, text=True)
        if r.returncode:
            raise RuntimeError(r.stderr[-300:])
        frame = OUT / "frame.png"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(max(0.0, full - 0.6)), "-i", str(src),  # final card is on screen in the last second
                        "-frames:v", "1", "-vf", "crop=ih*3/4:ih:(iw-ih*3/4)/2:0", str(frame)])
        thumb.cover(card or (str(frame) if frame.exists() else None), title.replace("I PACKED ", "I PACKED\n", 1) if len(title) > 16 else title,
                    OUT / "slot_cover.jpg", sub="PACK OPENING", color="gold", bg=str(frame) if card and frame.exists() else None)
        ov.unlink(missing_ok=True); frame.unlink(missing_ok=True)
        from fmm import motion
        motion.lead_with_cover(OUT / "slot.mp4", OUT / "slot_cover.jpg")  # final card + ATB face in frame 0
        from fmm import describe
        caption = caption or describe.caption_for(f["id"]) or PACK_CAPTION.read_text(encoding="utf-8").replace("{title}", title.title())
        inbox.mark_pack(f)
        finish("2200", "reel", "pack", OUT / "slot.mp4", caption, [], load_state())
        return True
    except Exception as ex:
        print("pack Reel skipped:", str(ex)[:150])
        return False


def build_versions(slot):
    """Two versions of one player (GOAT vs WASTE) over your meme clip. Needs a 'meme…' video in the Drive folder."""
    st = load_state()
    st["reel_n"] = st.get("reel_n", 0) + 1
    STATE.write_text(json.dumps(st, indent=1, ensure_ascii=False), encoding="utf-8")
    if st["reel_n"] % 2:
        return False
    try:
        from fmm import versions, inbox
        used = set(st.get("used_versions", []))
        # new cards of this week vs their old versions (only clear stat gaps); nothing worth it -> normal Reel
        fresh, _, _ = latest_players()
        week_ago = (dt.datetime.now(dt.UTC) - dt.timedelta(days=7)).strftime("%Y-%m-%dT%H:%M:%S")
        new = [p for p in fresh.values() if (p.get("added") or "") >= week_ago]
        pr = next((p for p in versions.new_vs_old(new) if p["irony"] and p["name"] not in used
                   and confirmed_only({"g": p["good"], "b": p["bad"]}).keys() == {"g", "b"}
                   and all((renderz.CARDS / f"{c['id']}.png").exists() or ensure_card(c, fresh) for c in (p["good"], p["bad"]))),
                  None)
        if not pr:
            return False
        meme = inbox.meme_clip()
        if not meme:
            print("EA-logic Reel skipped: upload a meme clip named 'meme ….mp4' to the Drive folder")
            return False
        if OUT.exists():
            shutil.rmtree(OUT)
        versions.make_reel(pr, meme, OUT)
        (OUT / "caption.txt").write_text(versions.caption(pr), encoding="utf-8")
        st = load_state()
        st.setdefault("used_versions", []).append(pr["name"])
        finish(slot, "reel", "versions", OUT / "slot.mp4", versions.caption(pr), [pr["good"], pr["bad"]], st)
        return True
    except Exception as ex:
        print("EA-logic Reel skipped:", str(ex)[:150])
        return False


def build(slot):
    from fmm import brand, motion
    _SLOT["v"] = slot
    if slot == "pack" and build_pack():  # manual: slots.yml build with slot "pack"
        return
    if False and slot == "2200" and build_pack():  # owner 11 Dec: pack Reels dropped (median 564 views); manual "pack" still works
        return
    if GAMEPLAY_REELS and build_from_inbox(slot):  # owner 19 Nov: gameplay Reels paused (bad quality)
        return
    if SLOTS.get(slot) == "reel" and build_versions(slot):  # every 2nd Reel: "EA Sports Logic"
        return
    kind = SLOTS.get(slot, "photo")  # one-off slots from featured.json "force" (owner 17 Dec: 10:00 Winter Wonders post)
    state = load_state()
    fresh, db, made = latest_players()
    ctype, players, pool = pick(kind, fresh, db, state)
    if ctype == "skip":  # nothing strong to review: evergreen "Can you stop on…?" game instead (11 Nov study)
        ctype, players = "stopgame", sorted(fresh.values(), key=lambda x: -(x.get("ovr") or 0))[:24]
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    from fmm import ready
    if got := ready.REELS.get(f"{dt.date.today().isoformat()}-{slot_now()}"):  # owner 28 Dec: finished pack Shorts take this slot
        try:
            return finish(slot, "reel", got[1], ready.fetch(got[0], OUT, "slot"), got[2], [], state)
        except Exception as ex:  # never an empty slot
            print("ready video failed, normal post instead:", str(ex)[:150])
    if ctype in ("prime", "real", "formation", "cardwall"):
        try:
            from fmm import cardwall, edits, formation
            if ctype == "cardwall":
                media, caption, used = cardwall.build(cardwall.PLAN[f"{dt.date.today().isoformat()}-{slot_now()}"], OUT)
                return finish(slot, kind, ctype, media, caption, used, state)
            if ctype == "formation":
                media, caption, used = formation.build(formation.PLAN[f"{dt.date.today().isoformat()}-{slot_now()}"], OUT)
                return finish(slot, kind, ctype, media, caption, used, state)
            media, caption, used = (edits.build_prime if ctype == "prime" else edits.build_real)(OUT)
            return finish(slot, kind, ctype, media, caption, used, state)
        except Exception as ex:  # never an empty slot
            print(ctype, "failed, VS instead:", str(ex)[:150])
            ctype = "vs"
    if ctype == "legendvs":
        try:
            from fmm import vs
            media, caption, a, b = vs.build_legend(OUT)
            return finish(slot, kind, "legendvs", media, caption, [a, b], state)
        except Exception as ex:  # never an empty slot
            print("legend vs failed, VS instead:", str(ex)[:150])
            ctype = "vs"
    if ctype == "vs":
        try:
            from fmm import vs
            media, caption, a, b = vs.build(OUT)
            return finish(slot, kind, "vs", media, caption, [a, b], state)
        except Exception as ex:  # never an empty slot
            print("vs failed, Choose 1 instead:", str(ex)[:150])
            ctype = "choose"
    if ctype in ("xi", "gem", "worth", "meme", "compare4", "pick3", "rank10", "ubsl", "choose", "statrank", "goat", "statxi", "shardguide", "attacks", "backfour", "legends", "frontthree", "podium"):
        media, caption = build_extra(ctype, players, pool, fresh, state)
        ctype = state.pop("_fallback", ctype)  # a fallback post is logged/labelled as its real type
        return finish(slot, kind, ctype, media, caption, players[:1], state)
    for p in players:
        p["card"] = ensure_card(p, fresh)
    players = [p for p in players if p.get("card")]
    if not players:
        print("no usable cards this time"); return
    p = players[0]
    r = rv.review(p, pool)
    if ctype == "review_post":
        post = {"id": "slot", "type": "review", "tag": "New Card Review", "player": p["name"],
                "subtitle": f"{p['ovr']} OVR • {p['pos']}", "card": p["card"], "tier": "gold",
                "pros": r["short_pros"], "cons": r["short_cons"], "score": r["score"],
                "verdict": r["verdict"], "group": r["group"], "info": p, "pool": pool}
        media, caption = brand.render(post, OUT), r["caption"]
    elif ctype == "review_reel":
        cover_text = {"MUST BUY": "THIS CARD\nIS BROKEN!!", "WORTH IT": "WORTH IT?!", "SITUATIONAL": "BUY OR NOT?",
                      "SKIP": "DON'T BUY\nTHIS!!"}[r["verdict"]]
        reel = {"id": "slot", "voice": "review", "cover": {"subject": p["card"], "text": cover_text, "sub": f"{p['ovr']} OVR {p['name']}",
                                         "color": "green" if r["score"] >= 9 else "red"},
                "scenes": [
            {"scene": "reveal", "title": "New Card", "sub": f"{p['ovr']} OVR {p['name']}", "card": p["card"]},
            {"scene": "image", "image": str(brand.render(  # owner: review Reels must show the full stats
                {"id": "stats", "type": "review", "tag": "New Card Review", "player": p["name"],
                 "subtitle": f"{p['ovr']} OVR • {p['pos']}", "card": p["card"], "tier": "gold",
                 "pros": r["short_pros"], "cons": r["short_cons"], "score": r["score"], "verdict": r["verdict"],
                 "group": r["group"], "info": p, "pool": pool}, OUT))},
            {"scene": "stamp", "title": f"FMM Rating {r['score']}/10", "text": r["verdict"],
             "color": list(VERDICT_COLOR[r["verdict"]]), "card": p["card"]}]}
        media, caption = motion.render_reel(reel, OUT), r["caption"]
        # hook test: main post uses the best hook style so far (weekly report), the Instagram Trial Reel tries the
        # least-tested other style; same video, only the first line differs
        ok = [i for i, h in enumerate(rv.HOOKS) if r["score"] >= 9 or ("BROKEN" not in h and "INSANE" not in h)]
        tries = state.get("hook_tries", {})
        best = state.get("hook_best") if state.get("hook_best") in ok else ok[0]
        test = min([i for i in ok if i != best], key=lambda i: tries.get(str(i), 0), default=None)
        line = lambda i: rv.HOOKS[i].format(name=p["name"], ovr=p["ovr"], pos=p["pos"])
        first = caption.splitlines()[0]
        caption = caption.replace(first, line(best), 1)
        (OUT / "hooks.json").write_text(json.dumps({"main": best, "trial": test}), encoding="utf-8")
        if test is not None:
            (OUT / "trial_caption.txt").write_text(caption.replace(line(best), line(test), 1), encoding="utf-8")
            state.setdefault("hook_tries", {})[str(test)] = tries.get(str(test), 0) + 1
    elif ctype == "stopgame":
        from fmm import cardstats, fmf

        target, kind_ = stop_target(list(pool) + list(players))  # all new cards of the week, not only the top 24
        state["_stop"] = {"stop": kind_, "stop_id": str(target["id"]), "stop_name": f"{target['ovr']} {SAY.get(target['name'], target['name'])}"}  # logged with the post -> new vs famous report

        others = stop_others(target, list(pool) + list(players))  # owner 30 Nov: famous cards, never empty
        name = f"{target['ovr']} {SAY.get(target['name'], target['name']).upper()}"
        reel = {"id": "slot", "outro": False, "voice": "stopgame",
                "cover": {"subject": target["card"], "text": "CAN YOU\nSTOP ON HIM?", "sub": name, "color": "gold"},
                "scenes": [{"scene": "stopgame", "target": name, "target_card": target["card"], "cards": others}]}
        media = motion.render_reel(reel, OUT)
        caption = (f"Can you stop on {target['ovr']} {SAY.get(target['name'], target['name'])}? 🤔 #{part_no(state, 'stopgame')}\n\nPause the video on him and screenshot it 📸\n"
                   "Comment how many tries it took 👇\nNew one every night at 10 PM 🔔\n\n#FCMobile #FIFAMobile #EAFC #FMM")
    elif ctype == "countdown":
        reel = {"id": "slot", "cover": {"subject": players[0]["card"], "text": f"TOP {min(7, len(players))}\nNEW CARDS",
                                         "sub": f"#1 IS {players[0]['ovr']} OVR!", "color": "gold"},
                "scenes": [{"scene": "countdown", "position": "NEW CARDS",
                                           "players": [{"name": x["name"], "card": x["card"]} for x in players[:7]][::-1]}]}
        media = motion.render_reel(reel, OUT)
        caption = (f"🔥 This week's new FC Mobile players — top {min(7, len(players))} by OVR\n\n"
                   + "\n".join(f"{i + 1}. {x['ovr']} {x['pos']} {x['name']}" for i, x in enumerate(players[:7]))
                   + "\n\n👇 Which one are you getting?\n\n#FCMobile #FIFAMobile #EAFC #FCMobileCards #FMM")
    elif ctype == "tierlist":
        scored = sorted(((rv.review(x, pool)["score"], x) for x in players), key=lambda t: -t[0])
        tiers = {"S": [], "A": [], "B": [], "C": []}
        for s, x in scored:
            tiers["S" if s >= 9 else "A" if s >= 8 else "B" if s >= 7 else "C"].append(x["card"])
        reel = {"id": "slot", "cover": {"subject": scored[0][1]["card"], "text": "TIER LIST!", "sub": "WHO'S S TIER?",
                                         "color": "purple"},
                "scenes": [{"scene": "tierlist", "title": "New Cards Tier List",
                                           "tiers": {k: v for k, v in tiers.items() if v}}]}
        media = motion.render_reel(reel, OUT)
        caption = ("📊 FMM tier list: this week's new FC Mobile cards\n\n"
                   + "\n".join(f"{t}: " + ", ".join(f"{x['name']} {x['ovr']}" for s, x in scored
                                                    if (t == 'S' and s >= 9) or (t == 'A' and 8 <= s < 9)
                                                    or (t == 'B' and 7 <= s < 8) or (t == 'C' and s < 7))
                             for t in "SABC")
                   + "\n\n👇 Agree or disagree? Tell us who's misplaced!\n\n#FCMobile #FCMobile27 #TierList #FMM")
    elif ctype == "guess":
        # owner 16 Nov: at least one more clue (country / club); new cards often lack them -> other versions of him
        same = [x for x in pool if x.get("name") == p["name"] and (x.get("nation") or x.get("club"))]
        nation = p.get("nation") or next((x["nation"] for x in same if x.get("nation")), "")
        club = p.get("club") or next((x["club"] for x in same if x.get("club") and x["club"] != "Icons"), "")
        event = re.sub(r"^PROGRAM_|\d+$", "", str(p.get("program") or "")).replace("_", " ").strip().replace("HEROS", "HEROES")
        hints = [f"{p['ovr']} OVR", p["pos"], nation, club, f"{event} card" if event and not (nation and club) else ""]
        post = {"id": "slot", "type": "guess", "card": p["card"], "hints": [h for h in hints if h][:4]}
        media = brand.render(post, OUT)
        caption = ("🤔 GUESS THE PLAYER!\n\nHints are on the card. First correct answer gets a shout-out 🏆\n"
                   "Answer in our next post 👇\n\n#FCMobile #FCMobile27 #GuessThePlayer #FMM")
        state.setdefault("used_photo", []).append(str(p["id"]))
        state.setdefault("reveal", []).append({"name": p["name"], "ovr": p["ovr"], "date": dt.date.today().isoformat()})
    elif ctype == "rate":
        post = {"id": "slot", "type": "rate", "card": p["card"]}
        media = brand.render(post, OUT)
        caption = (f"⭐ Rate {p['ovr']} OVR {p['name']} ({p['pos']}) from 1 to 10!\n\n"
                   "Be honest — is he worth the hype? 👇\n\n#FCMobile #FCMobile27 #RateTheCard #FMM")
        state.setdefault("used_photo", []).append(str(p["id"]))
    else:  # versus -> full stats comparison (reference: assets/references/vs_1v1_stats.png)
        a, b = players[0], players[1] if len(players) > 1 else players[0]
        for x in (a, b):
            x["program_name"] = program_name(x.get("program"))
        media = brand.render({"id": "slot", "type": "compare", "a": a, "b": b}, OUT)
        caption = (f"{a['name'].split()[-1]} vs {b['name'].split()[-1]}: Who Wins? ⚔️\n\n"
                   f"{a['ovr']} {a['name']} ({a['pos']}) vs {b['ovr']} {b['name']} ({b['pos']})\n\n"
                   f"Only one goes in your starting XI. Who's your pick and why? 👇\n\n"
                   f"#FCMobile #FIFAMobile #EAFC #CardBattle #FMM")
    if ctype.startswith("review"):
        state["featured"] += [str(p["id"]), f"{p.get('name')}|{p.get('ovr')}|{p.get('pos')}"]
    finish(slot, kind, ctype, media, caption, players, state)


def stop_others(target, players):
    """Owner 30 Nov: 30+ cards to flash, famous players' best-known cards first, never empty."""
    from fmm import versions
    cards = {**versions.library(), **{str(p.get("id")): p for p in players}}
    stars = [s.lower() for s in STOP_GAME_STARS]
    has = lambda p: (renderz.CARDS / f"{p['id']}.png").exists() and p.get("name") != target["name"]
    famous = sorted([p for p in cards.values() if any(s in (p.get("name") or "").lower() for s in stars) and has(p)],
                    key=lambda p: -(p.get("ovr") or 0))
    rest = sorted([p for p in cards.values() if has(p) and p not in famous], key=lambda p: -(p.get("ovr") or 0))
    seen, out = set(), []
    for p in famous + rest:  # one card per player, so the loop shows 30+ different faces
        if p["name"] not in seen:
            seen.add(p["name"]); out.append(str(renderz.CARDS / f"{p['id']}.png"))
    return out[:36]


def winner(log, min_views=10000):
    """Best stop game posted 3-14 days ago with min_views+ on YouTube, never reposted yet."""
    from fmm import youtube
    now = dt.datetime.now(dt.timezone(dt.timedelta(hours=6)))
    a, b = [(now - dt.timedelta(days=d)).strftime("%Y-%m-%d") for d in (14, 3)]
    again = {e.get("stop_id") for e in log if e.get("stop") == "again"}
    c = {e["youtube"]: e for e in log if e.get("stop_id") and e.get("youtube") and a <= e.get("at", "") < b
         and e["stop_id"] not in again}
    if not c:
        return None
    ids = list(c)[-50:]
    st = youtube.service().videos().list(id=",".join(ids), part="statistics").execute()["items"]
    best = max(st, key=lambda v: int(v["statistics"].get("viewCount", 0)), default=None)
    return c[best["id"]] if best and int(best["statistics"].get("viewCount", 0)) >= min_views else None


def brazilians(players=()):
    """Names of Brazilian players (RenderZ nation), newest card first. Brazil = our #1 Instagram country (24%, 12 Dec)."""
    from fmm import versions
    cards = [c for c in [*players, *versions.library().values()] if c.get("nation") == "Brazil" and (c.get("ovr") or 0) >= 120]
    return list(dict.fromkeys(c["name"] for c in sorted(cards, key=lambda c: ((c.get("added") or "")[:10], c["ovr"]), reverse=True)))


def stop_target(players, famous_only=False, brazil=False):
    """Owner 26 Nov: every new 122-124 card of the week first (each once, across the 21:00 Reel and the YouTube
    extras), then the famous list in his order. -> (player with "card", "new" | "famous")."""
    from fmm import cardstats, fmf
    from fmm.poster import LOG as poster_log
    log = json.loads(poster_log.read_text(encoding="utf-8")) if poster_log.exists() else []
    used = {e.get("stop_id") for e in log if e.get("stop_id")}
    week_ago = (dt.datetime.now(dt.UTC) - dt.timedelta(days=7)).strftime("%Y-%m-%dT%H:%M:%S")
    used_names = {e.get("stop_name") for e in log if e.get("stop_name")}
    # owner 2 Dec: stop games from 28 Nov had the wrong cover / missed Instagram -> post them again first, everywhere
    redo_file = ROOT / "content" / "stop_redo.json"
    if redo_file.exists():
        redone = {e.get("stop_id") for e in log if e.get("stop") == "redo"}
        byid = {str(p.get("id")): p for p in players}
        for r in json.loads(redo_file.read_text(encoding="utf-8")).get("queue", []):
            path = renderz.CARDS / f"{r['stop_id']}.png"
            if r["stop_id"] in redone or not path.exists():
                continue
            ovr, name = r["stop_name"].split(" ", 1)
            p = dict(byid.get(r["stop_id"]) or {"id": r["stop_id"], "name": name, "ovr": int(ovr)})
            p["card"] = str(path)
            return p, "redo"
    # owner 9 Dec: stop games for these names next, in order (featured.json "stop_queue"), each once since queued
    feat = json.loads((ROOT / "content" / "featured.json").read_text(encoding="utf-8"))
    sq = feat.get("stop_queue") or {}
    for name in sq.get("names", []):
        if any(e.get("stop_name", "").endswith(" " + SAY.get(name, name)) and e.get("at", "") >= sq.get("since", "")
               for e in log):
            continue
        c = max((c for c in cardstats.load(max_age_days=30) if c["name"] == name), key=lambda c: c["ovr"], default=None)
        if c and (renderz.CARDS / f"{c['id']}.png").exists():
            return {**c, "card": str(renderz.CARDS / f"{c['id']}.png")}, "famous"
    # owner 11 Dec (spike study): repeats killed the stop-game spike (Ronaldinho x6 -> 8 views) -> no weekly Ronaldinho, no winner reposts
    new = sorted((p for p in players if 122 <= (p.get("ovr") or 0) <= 124 and (p.get("added") or "") >= week_ago
                  and str(p["id"]) not in used and f"{p['ovr']} {p['name']}" not in used_names),
                 key=lambda p: (p.get("nation") != "Brazil", -(p.get("ovr") or 0)))  # owner 12 Dec: new Brazilians first
    if brazil:
        new = [p for p in new if p.get("nation") == "Brazil"]
        br = brazilians(players)  # owner 23 Dec: famous Brazilians first, then the others
        br = [n for n in STOP_GAME_STARS if n in br] + [n for n in br if n not in STOP_GAME_STARS]
    for p in ([] if famous_only else new):  # 26 Nov: new cards often have no image yet -> build it (RenderZ, else FC Mobile Forum art)
        p = dict(p)
        try:
            p["card"] = p.get("card") or ensure_card(p, {})
        except Exception:
            p["card"] = None
        if not p["card"]:
            from fmm import shards
            from fmm.attacks import card_for
            f = card_for(p["name"], [c for c in shards.forum_cards() if c["ovr"] == p["ovr"]])
            p["card"] = f and f["card"]
        if p["card"]:
            return p, "new"
    # owner 11 Dec: never the same face twice in 30 days; else the one used longest ago
    month_ago = (dt.datetime.now() - dt.timedelta(days=30)).strftime("%Y-%m-%d")
    cards = confirmed_only({c["id"]: c for c in cardstats.load(max_age_days=30)})
    have = {c["name"] for c in cards.values()}
    pool_names = list(dict.fromkeys([n for n in (br if brazil else []) if n in have] + list(STOP_GAME_STARS) + [c["name"] for c in sorted(cards.values(), key=lambda c: -c["ovr"]) if c["ovr"] >= 121 and c.get("name")]))
    said = lambda e: e.get("stop_name") or ((e.get("caption") or "")[:60] if "stop on" in (e.get("caption") or "")[:30] else "")
    last = {n: max((e.get("at", "") for e in log if (SAY.get(n) or n) in said(e) or n in said(e)), default="")
            for n in pool_names}
    name = next((n for n in pool_names if last[n] < month_ago), min(pool_names, key=lambda n: last[n]))
    target = max((c for c in cards.values() if c["name"] == name), key=lambda c: c["ovr"], default=None)
    if target is None:  # Choudhury / Chhetri: only on FC Mobile Forum (owner: Forum alone is enough)
        from fmm import shards
        from fmm.attacks import card_for
        target = card_for(name, shards.forum_cards())
    target = dict(target) if target else dict(players[0])
    if "card" not in target:
        path = renderz.CARDS / f"{target['id']}.png"
        if not path.exists():
            renderz.CARDS.mkdir(parents=True, exist_ok=True)
            fmf.build_card({**target, "layout": {}, "colors": {}}).save(path)
        target["card"] = str(path)
    return target, "famous"


def finish(slot, kind, ctype, media, caption, players, state):
    # 2 Dec: state saves union lists, so an answered entry came back unanswered and repeated on every post forever
    told = {(r["name"], r["date"]) for r in state.get("reveal", []) if r.get("done")}
    pending = [r for r in state.get("reveal", []) if not r.get("done") and (r["name"], r["date"]) not in told]
    if pending and ctype != "guess":  # answer to the last "guess the player"
        r = pending[-1]
        # 3 Dec: the answer became the next post's title ("Last Guess answer: Maradona" on a Top 10 LB) -> end of caption only
        caption = caption + f"\n\nP.S. Last 'Guess the Player' answer: {r['ovr']} OVR {r['name']} ✅"
        for x in pending:
            x["done"] = True
    (OUT / "caption.txt").write_text(caption, encoding="utf-8")
    manifest = {"slot": slot, "kind": kind, "type": ctype, "media": Path(media).name,
                "players": [x["id"] for x in players], "built": dt.datetime.now().isoformat(timespec="minutes"),
                **state.pop("_stop", {})}
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=1), encoding="utf-8")
    state["history"] = (state["history"] + [manifest])[-200:]
    STATE.write_text(json.dumps(state, indent=1, ensure_ascii=False), encoding="utf-8")
    print("built", manifest)


XI_SLOTS = [("gk", 1), ("def", 4), ("mid", 3), ("att", 3)]
MEMES = [("When you finally pack {name}", "When you check his weak foot"),
         ("Me saving gems for 3 weeks", "EA dropping {ovr} OVR {name} on Thursday"),
         ("{name} on paper: {ovr} OVR", "{name} in my squad after 5 losses"),
         ("Opponent's {name}", "My {name}"),
         ("Me: one more pack", "Me 2 hours later, still no {name}")]
TAGS = "#FCMobile #FIFAMobile #EAFC #FMM"
STOP_GAME_STARS = ("C. Ronaldo", "Messi", "Neymar Jr", "Lamine Yamal", "Vini Jr.", "Haaland", "Ibrahimović",  # owner order 23 Nov
                   "Ronaldinho", "Zidane", "Choudhury", "Chhetri",
                   # + national heroes of the best-paying YouTube countries (owner 23 Nov): USA, Australia, Canada,
                   # England, Germany, Switzerland, Denmark, Netherlands, Norway (Sweden = Zlatan above)
                   "Pulisic", "Cahill", "Davies", "Kane", "Müller", "Shaqiri", "Laudrup", "Cruyff", "Ødegaard",
                   # owner 4 Dec: the world's most famous players (all have confirmed cards; checked 4 Dec)
                   "Mbappé", "Bellingham", "Salah", "De Bruyne", "Modrić", "Pelé", "Maradona", "Beckham", "Henry", "Kaká",
                   "Ronaldo", "Maldini", "Iniesta", "Xavi", "Pirlo", "Totti", "Buffon", "Rooney", "Gerrard", "Drogba",
                   "Pedri", "Saka", "Musiala", "Griezmann", "Kvaratskhelia", "Palmer", "Foden", "Rodri", "Valverde",
                   "Osimhen", "Eto'o", "Beckenbauer", "Raúl", "Casillas", "Lampard", "Shevchenko")
SAY = {"Cahill": "Tim Cahill", "Davies": "Alphonso Davies", "Laudrup": "Michael Laudrup", "Choudhury": "Hamza Choudhury", "Chhetri": "Sunil Chhetri", "Ibrahimović": "Zlatan", "C. Ronaldo": "Ronaldo", "Ronaldo": "R9 Ronaldo", "Neymar Jr": "Neymar", "Vini Jr.": "Vinicius", "Lamine Yamal": "Yamal"}
# Trial Reel hooks for photo formats (non-followers only); the weekly report compares them with the main first line
TRIALS = True  # owner 4 Dec: back on (Omar method): a 2nd hook to non-followers only; Tuesday report picks the winning hook style
PHOTO_HOOKS = {"statrank": ["Most people get number 1 wrong 👀", "Number 1 surprised me 😳", "Is your favourite on this list? 🤔"],
               "xi": ["This XI costs less than you think 🤑", "Budget team that actually wins 💰", "No gems needed for this XI 😮"],
               "vs": ["The stats decide this one 📊", "One stat changes everything 😳", "Closer than you think 🤯"],
               "choose": ["Only one makes your team 🤔", "This pick is harder than it looks 😬", "Most people pick the wrong one 👀"]}


def post_trial(reel_file, caption, ctype):
    """4 Dec (Omar method): same Reel as an Instagram Trial Reel (non-followers only) with another first line.
    The Tuesday report compares hooks. A failure never touches the main post."""
    alt = PHOTO_HOOKS.get(ctype)
    if not (TRIALS and alt and reel_file and "\n" in caption):
        return
    try:
        from fmm import poster
        from fmm.captions import polish
        t = polish(alt[dt.date.today().toordinal() % len(alt)] + "\n\n" + caption.split("\n", 1)[1].lstrip())
        poster.log({"kind": "reel", "file": str(reel_file), "type": f"{ctype}_trial", "hook": t.splitlines()[0],
                    "instagram": poster.ig_reel(reel_file, t, trial=True)})
        print("trial reel posted:", t.splitlines()[0])
    except Exception as ex:
        print("trial reel skipped:", str(ex)[:150])


def next_pair(latest, state, pool=()):
    """A new card vs the best card at the exact same position (old cards count), never a pair battled before.
    Owner rule: never compare players with different positions."""
    used = set(state.get("used_pairs", []))
    pool = confirmed_only({str(p["id"]): p for p in pool}).values()  # cross-check rule applies to old cards too
    rivals = [p for p in list(latest) + list(pool) if (renderz.CARDS / f"{p['id']}.png").exists() or p.get("img_bg")]
    hype = lambda p: (p.get("ovr") or 0) >= 122  # owner: fans only care about 122+ cards
    rivals, latest = [q for q in rivals if hype(q)], [p for p in latest if hype(p)]
    times = lambda p: sum(p["name"] in k.split("|") for k in used)
    for p in sorted(latest, key=times):  # least-battled new card first (stable: keeps newest/trending order)
        same = sorted([q for q in rivals if q.get("pos") == p.get("pos") and q["name"] != p["name"]],
                      key=lambda q: -(q.get("ovr") or 0))
        for q in same:
            key = "|".join(sorted([p["name"], q["name"]]))
            if key not in used:
                state.setdefault("used_pairs", []).append(key)
                return [p, q]
    return []


def render_versus(pair, fresh):
    from fmm import brand
    a, b = pair[0], pair[1] if len(pair) > 1 else pair[0]
    for x in (a, b):
        x["card"] = x.get("card") or ensure_card(x, fresh)
        x["program_name"] = program_name(x.get("program"))
    post = {"id": "slot", "type": "compare", "a": a, "b": b}
    caption = (f"{a['name'].split()[-1]} vs {b['name'].split()[-1]}: Who Wins? ⚔️\n\n"
                   f"{a['ovr']} {a['name']} ({a['pos']}) vs {b['ovr']} {b['name']} ({b['pos']})\n\n"
               f"Only one goes in your starting XI. Who's your pick and why? 👇\n\n"
               f"#FCMobile #FIFAMobile #EAFC #CardBattle #FMM")
    return brand.render(post, OUT), caption


def build_extra(ctype, latest, pool, fresh, state):
    """Best Budget XI, Hidden Gem, Is the event worth it?, memes."""
    from fmm import brand
    import random
    for p in list(fresh.values())[:24]:  # make sure the latest cards all have images
        try:
            ensure_card(p, fresh)
        except Exception as ex:
            print("card skipped", p.get("name"), str(ex)[:60])
    have, names = [], set()
    pool = list(confirmed_only({str(p.get("id")): p for p in pool}).values())  # cross-check applies here too
    for p in sorted(pool, key=lambda p: p.get("added") or "", reverse=True):  # one card per player (newest)
        if p.get("stats") and (renderz.CARDS / f"{p['id']}.png").exists() and p.get("name") not in names:
            names.add(p.get("name"))
            have.append({**p, "card": str(renderz.CARDS / f"{p['id']}.png")})
    rnd = random.Random(dt.date.today().toordinal())
    if ctype == "xi":
        # owner's weekly cycle at 13:00 (new cards drop Thursday): Thu attack, Fri defence, Sat midfield,
        # Sun starting XI, Mon all 4 as one swipe post; Tue/Wed other formats. The team is picked Thursday and kept.
        from fmm import shards  # owner: budget = under 14k Star Shards, price confirmed by 2 sites
        today = dt.date.today()
        wk = state.get("xi_week") or {}
        forced = str(state.get("force", {}).get(f"{today.isoformat()}-1300") or "")  # e.g. "xi:defence" (one-off order)
        fresh_team = (today.weekday() == 3 and ":" not in forced) or forced == "xi:attack" or not wk.get("team") or \
            (today - dt.date.fromisoformat(wk["start"])).days > 5
        if fresh_team:
            try:
                cheap = shards.budget_cards()  # highest OVR first, cheaper first on ties
            except Exception as ex:  # a price site down/blocked: no unverified prices, post a battle instead
                print("shard prices unavailable:", str(ex)[:100])
                cheap = []
            team, used = [], set()
            # 4-3-3 in the template's order; each slot takes its exact position first, then a close fit
            for want in (["GK"], ["LB", "LWB"], ["CB"], ["CB"], ["RB", "RWB"], ["CDM", "CM"], ["CM"], ["CAM", "CM"],
                         ["LW", "LM"], ["ST", "CF"], ["RW", "RM"]):
                p = next((p for w in want for p in cheap if p["pos"] == w and p["id"] not in used), None)
                if p:
                    used.add(p["id"])
                team.append(p or {"name": "?", "ovr": "", "pos": want[0]})
            if sum(1 for p in team if p.get("name") != "?") < 8:  # too few cards known (prices down)
                if not wk.get("team"):
                    state["_fallback"] = "versus"  # label it as what it is, never "Best Cheap XI"
                    return render_versus(next_pair(latest, state, pool), fresh)
                fresh_team = False  # reuse last saved lineup (owner 16 Nov: never a VS post under the XI label)
            if fresh_team:  # only a complete new lineup replaces the saved one
              state["xi_week"] = {"start": today.isoformat(),
                                "team": [{k: p.get(k) for k in ("id", "name", "ovr", "pos", "shards", "img_player", "img_bg")}
                                         for p in team]}
        if not fresh_team:  # same team all week; card images are rebuilt from the saved art links when missing
            from fmm import fmf
            team = []
            for p in wk["team"]:
                p = {**p, "layout": {}, "colors": {}}
                path = renderz.CARDS / f"{p['id']}.png"
                if p.get("name") != "?" and not path.exists() and p.get("img_bg"):
                    try:
                        renderz.CARDS.mkdir(parents=True, exist_ok=True)
                        fmf.build_card(p).save(path)
                    except Exception as ex:
                        print("card image skipped", p["name"], str(ex)[:60])
                p["card"] = str(path) if path.exists() else None
                team.append(p)
        real = lambda ps: [p for p in ps if p.get("name") != "?"]
        line = lambda ps: "\n".join(f"{p['pos']} {p['ovr']} {p['name']} – {p['shards']:,} shards" for p in real(ps))
        parts = {"attack": ("ATTACK", team[8:], 1), "defence": ("DEFENCE", team[:5], 2), "midfield": ("MIDFIELD", team[5:8], 3)}

        def part(key):
            name, ps, i = parts[key]
            sub = sum(p["shards"] for p in real(ps))
            return ({"id": f"xi_{today:%Y%m%d}_{key}", "type": "xi_part", "title": "Best Budget XI",
                     "subtitle": f"Part {i}/3 • {name} • {sub:,} shards", "players": real(ps)},
                    f"Best Cheap {name.title()} in FC Mobile 💰\n\nBudget XI part {i}/3, every card under 14k Star Shards"
                    f"\n\n{line(ps)}"
                    f"\n\n{name.title()} total: {sub:,} Star Shards. Next part tomorrow at the same time 👀"
                    f"\n\n{TAGS} #BudgetSquad")
        total = sum(p.get("shards") or 0 for p in real(team))
        post = {"id": "slot", "type": "xi", "title": "Best Budget XI", "subtitle": "Every card under 14,000 Star Shards",  # title fits (owner: the design that hit)
                "players": team}
        caption = (f"Best Cheap Beast H2H Lineup 💰🔥\n\nEvery card under 14k Star Shards, built for H2H\n\n{line(team)}"
                   f"\n\nWhole team: {total:,} Star Shards (prices: FC Mobile Forum)"
                   "\n\nWho would you swap in? 👇 Save this for your next rebuild 📌\n\n" + TAGS + " #BudgetSquad")
        step = forced.split(":", 1)[1] if ":" in forced else \
            {2: "xi", 3: "attack", 4: "defence", 5: "midfield", 6: "xi"}.get(today.weekday(), "all")  # Wed + Sun: full lineup (owner: every 3-5 days)
        if step in parts:
            post, caption = part(step)
        elif step == "all":  # Monday: attack, defence, midfield + the pitch in one swipe post; slots.post() reads it
            files = [Path(brand.render(part(k)[0], OUT)).name for k in ("attack", "defence", "midfield")]
            (OUT / "carousel.json").write_text(json.dumps(files + ["slot.png"]), encoding="utf-8")
            caption = caption.replace("FMM BEST BUDGET XI:", "FMM BEST BUDGET XI, all 4 parts: swipe 👉")
    elif ctype == "gem":
        def gem_score(p):
            g = rv.group(p.get("pos", ""))
            peers = [x for x in have if rv.group(x.get("pos", "")) == g]
            pct = sum(rv.key_avg(x, g) <= rv.key_avg(p, g) for x in peers) / max(1, len(peers))
            low = sum((x.get("ovr") or 0) >= (p.get("ovr") or 0) for x in peers) / max(1, len(peers))
            return pct + low
        used = set(state.get("used_photo", []))
        top_ovr = max((x.get("ovr") or 0) for x in have)
        cands = [x for x in have if str(x["id"]) not in used and (x.get("ovr") or 0) < top_ovr - 2]
        if not cands:  # nothing "low OVR" to talk about yet -> a card battle instead
            return render_versus(next_pair(latest, state, pool), fresh)
        p = max(cands, key=gem_score)
        g = rv.group(p.get("pos", ""))
        labels = [(renderz.STAT_NAMES.get(k, k), p["stats"][k]) for k in sorted(
            [k for k in rv.GROUPS[g]["keys"] if k in p["stats"]], key=lambda k: -p["stats"][k])[:5]]
        post = {"id": "slot", "type": "gem", "card": p["card"], "subtitle": f"{p['ovr']} OVR {p['name']} • {p['pos']}",
                "stats": labels}
        state.setdefault("used_photo", []).append(str(p["id"]))
        caption = (f"{p['ovr']} {p['name']} is a HIDDEN GEM 💎\n\n{p['ovr']} OVR {p['name']} ({p['pos']}). Low OVR, but his key stats beat many "
                   f"higher-rated cards:\n" + "\n".join(f"• {l}: {v}" for l, v in labels)
                   + "\n\nWould you give him a chance? 👇\n\n" + TAGS + " #HiddenGem")
    elif ctype == "worth":
        by_prog = {}
        for p in latest:
            by_prog.setdefault(p.get("program") or "NEW", []).append(p)
        prog, cards = max(by_prog.items(), key=lambda kv: len(kv[1]))
        seen_names, uniq = set(), []
        for p in sorted(cards, key=lambda p: -(p.get("ovr") or 0)):
            if p.get("name") in seen_names:
                continue
            p["card"] = ensure_card(p, fresh)
            if p.get("card"):
                seen_names.add(p.get("name")); uniq.append(p)
        cards = uniq[:5]
        scores = [rv.review(p, pool)["score"] for p in cards]
        avg = sum(scores) / max(1, len(scores))
        verdict = "WORTH IT" if avg >= 8 else "SITUATIONAL" if avg >= 7 else "SKIP"
        name = program_name(prog)
        post = {"id": "slot", "type": "worth", "event": name, "cards": [p["card"] for p in cards], "verdict": verdict,
                "note": f"Average FMM rating of its top cards: {avg:.1f}/10"}
        caption = (f"🤔 Is the {name} event worth your gems?\n\nTop cards:\n"
                   + "\n".join(f"• {p['ovr']} {p['name']} ({p['pos']}) — {s}/10" for p, s in zip(cards, scores))
                   + f"\n\nFMM verdict: {verdict}\n\nAre you spending? 👇\n\n" + TAGS)
    elif ctype == "rank10":  # weekly Top 10 per position from fcmobileforum.com/top-20 (cross-checked)
        from fmm import top20
        for _ in top20.POSITIONS:  # 12 Dec: a "Top 10" needs 10 cards (LM has 5) -> else the next position
            n = state.get("rank_n", 0); state["rank_n"] = n + 1
            pos = top20.POSITIONS[n % len(top20.POSITIONS)]
            ten = top20.top10(pos)
            if len(ten) == 10:
                break
        ten = top20.ensure_images(ten)
        if len(ten) < 6:
            return render_versus(next_pair(latest, state, pool), fresh)
        post = {"id": "slot", "type": "top10", "position": pos.upper(), "title": "This week",
                "players": [{"name": p["name"], "card": p["card"], "ovr": p.get("ovr")} for p in ten]}
        nl = "\n"
        caption = (f"Top 10 {pos.upper()} Right Now 🏆🔥{nl}{nl}The best {pos.upper()} cards in FC Mobile this week:{nl}{nl}"
                   + nl.join(f"{i + 1}. {p.get('ovr')} {p['name']} ({program_name(p.get('program'))})"
                             for i, p in enumerate(ten))
                   + f"{nl}{nl}Who's missing? 👇 Save this for your next upgrade 📌{nl}{nl}" + TAGS + f" #Top10 #{pos.upper()}")
    elif ctype == "compare4":  # Top 4 of the position with the most confirmed cards (ref: vs_top4_table.png)
        by_pos = {}
        for p in have:
            by_pos.setdefault(p.get("pos"), []).append(p)
        pos, cards = max(by_pos.items(), key=lambda kv: (len(kv[1]) >= 4, len(kv[1])))
        if len(cards) < 3:
            return render_versus(next_pair(latest, state, pool), fresh)
        top4 = sorted(cards, key=lambda p: (p.get("ovr") or 0, rv.key_avg(p, rv.group(pos))), reverse=True)[:4]
        post = {"id": "slot", "type": "compare4", "position": pos, "players": top4}
        from fmm.review import face_stats
        caption = (f"📊 Top {len(top4)} {pos} cards right now — stats compared\n\n"
                   + "\n".join(f"• {p['ovr']} {p['name']}: " + " ".join(f"{k} {v}" for k, v in face_stats(p).items())
                               for p in top4)
                   + "\n\nWho's your #1? 👇\n\n" + TAGS + f" #{pos}")
    elif ctype == "goat":
        from fmm import fmf
        for p in latest:
            path = renderz.CARDS / f"{p['id']}.png"
            if not path.exists():
                renderz.CARDS.mkdir(parents=True, exist_ok=True)
                fmf.build_card({**p, "layout": {}, "colors": {}}).save(path)
            p["card"] = str(path)
        media, _ = render_versus(latest, fresh)
        a, b = latest
        return media, (f"CR7 or Messi? The debate never ends ⚔️\n\n{a['ovr']} {a['name']} ({a['pos']}) vs "
                       f"{b['ovr']} {b['name']} ({b['pos']}): full stats in the picture.\n\n"
                       "Who's your GOAT in FC Mobile? 👇\n\n#FCMobile #FIFAMobile #EAFC #Ronaldo #Messi")
    elif ctype == "legends":  # Sun 17:00: two famous trios, "who wins? 1 or 2"
        from fmm import attacks
        img, caption = attacks.build_vs(OUT)
        if not img:
            state["_fallback"] = "versus"
            return render_versus(next_pair(latest, state, pool), fresh)
        return img, caption
    elif ctype in ("backfour", "frontthree"):  # Mon+Thu back four, Tue front three: cards x shard prices + a budget
        from fmm import buildfour
        img, caption = buildfour.build(OUT, line="front" if ctype == "frontthree" else "back")
        if not img:
            state["_fallback"] = "versus"
            return render_versus(next_pair(latest, state, pool), fresh)
        return img, caption
    elif ctype == "attacks":  # Sat 13:00: 3 famous attack trios as FC Mobile cards, comment 1/2/3
        from fmm import attacks
        img, caption = attacks.build(OUT)
        if not img:
            state["_fallback"] = "versus"
            return render_versus(next_pair(latest, state, pool), fresh)
        return img, caption
    elif ctype == "shardguide":  # weekly carousel: MUST CLAIM / WORTH THE SHARDS / WORTH BUT WAIT
        from fmm import shardguide
        wd = dt.datetime.now().weekday()
        sun = wd == 6  # Mon / Tue / Thu = one line of the team each (owner 17 Dec: 5 guides a week), Fri = all, Sun = cheap beasts
        shift = {0: 1, 1: 0, 3: 2}.get(wd)
        files, caption = shardguide.build(pool, fresh, OUT, ensure_card, line=None if shift is None else (dt.date.today().isocalendar()[1] + shift) % 3, cheap=sun)
        n = part_no(state, "shardguide")
        nxt = {0: "Tuesday", 1: "Thursday", 3: "Friday", 4: "Sunday", 6: "Monday"}.get(wd, "soon")
        caption = caption.replace("FMM Shard Guide:", f"FMM Shard Guide part {n}:", 1) + f"\n\nPart {n + 1} next {nxt} at 1 PM 🔔"
        if len(files) < 2:
            state["_fallback"] = "versus"
            return render_versus(next_pair(latest, state, pool), fresh)
        (OUT / "carousel.json").write_text(json.dumps([f.name for f in files]), encoding="utf-8")
        return files[0], caption
    elif ctype == "statxi":  # owner 16 Nov: Best XI by one stat on the pitch design, stat rotates weekly
        from fmm import cardstats, fmf
        stat = ["PAC", "DRI", "SHO", "PHY", "DEF", "PAS"][dt.date.today().isocalendar()[1] % 6]
        cards = [c for c in confirmed_only({c["id"]: c for c in cardstats.load()}).values() if c.get("name")]
        team, used = [], set()
        for want in (["GK"], ["LB", "LWB"], ["CB"], ["CB"], ["RB", "RWB"], ["CDM", "CM"], ["CM"], ["CAM", "CM"],
                     ["LW", "LM"], ["ST", "CF"], ["RW", "RM"]):
            cand = [c for c in cards if c["pos"] in want and c["name"] not in used]
            if not cand:
                continue
            c = max(cand, key=lambda c: ((c["face"].get(stat) or 0) if want != ["GK"] else c["ovr"], c["ovr"]))
            used.add(c["name"])
            path = renderz.CARDS / f"{c['id']}.png"
            if not path.exists():
                renderz.CARDS.mkdir(parents=True, exist_ok=True)
                fmf.build_card({**c, "layout": {}, "colors": {}}).save(path)
            team.append({**c, "card": str(path),
                         "label": f"{stat} {c['face'][stat]}" if want != ["GK"] and c["face"].get(stat) else f"{c['ovr']} OVR"})
        if len(team) < 11:
            state["_fallback"] = "versus"
            return render_versus(next_pair(latest, state, pool), fresh)
        name = STAT_NAME[stat]
        media = brand.render({"id": "slot", "type": "xi", "title": "Best XI",
                              "subtitle": f"By {name}: highest at every position", "players": team}, OUT)
        line = "\n".join(f"{p['pos']} {p['ovr']} {p['name']}: {p['label']}" for p in team)
        return media, (f"Best XI by {name} in FC Mobile ⚡🔥\n\nThe highest {name} card at every position (120+ cards):"
                       f"\n\n{line}\n\nWho would you swap in? 👇\n\n{TAGS} #BestXI")
    elif ctype == "statrank":  # Top 10 by one stat (series_today), from the cross-checked cards we have stats for
        stat, pos = series_today()
        icons = pos.startswith("ICONS")  # "ICONS ST RW": Icons only, those positions together
        poss = pos.split()[1:] if pos.startswith(("ALL", "ICONS")) else [pos]
        val = lambda c: c["face"].get(stat) or c.get("stats", {}).get(stat.lower(), 0)  # main stats or sub-stats (AGI, FIN...)
        try:  # every 120+ card with stats (FC Mobile Forum filter), events cross-checked like everything else
            from fmm import cardstats, fmf
            allc = list(confirmed_only({c["id"]: c for c in cardstats.load()}).values())
        except Exception as ex:
            print("card stats unavailable:", str(ex)[:100])
            allc = []
        if stat.startswith("PS_"):  # owner 16 Nov: PlayStyle lists (hottest topic: 1-4M views) from our player database
            want = stat[3:]
            norm = lambda x: re.sub(r"^PLAYSTYLE_|_[0-9]$", "", x.upper().replace(" ", "_"))
            lvl = lambda c: max([int(x[-1]) if x[-1].isdigit() else 1 for x in (c.get("playstyles") or []) if norm(x) == want] or [0])
            pdb = json.loads(renderz.DB.read_text(encoding="utf-8"))["players"]
            allc = [{**c, "face": {stat: lvl(c)}} for c in confirmed_only({str(k): v for k, v in pdb.items()}).values() if lvl(c)]
            poss = sorted({c["pos"] for c in allc}) if pos == "ANY" else poss
            val = lambda c: c["face"][stat]
        ranked, names = [], set()
        for p in sorted([c for c in allc if c.get("name") and c["pos"] in poss and (not icons or c.get("program") == "ICONS")], key=lambda c: (-val(c), -c["ovr"])):
            if p["name"] not in names:  # best card per player
                names.add(p["name"]); ranked.append(p)
        ranked = ranked[:10]
        for p in ranked:
            path = renderz.CARDS / f"{p['id']}.png"
            try:
                if stat.startswith("PS_"):
                    p["card"] = ensure_card(p, fresh) or None
                    continue
                if not path.exists():
                    renderz.CARDS.mkdir(parents=True, exist_ok=True)
                    fmf.build_card({**p, "layout": {}, "colors": {}}).save(path)
                p["card"] = str(path)
            except Exception as ex:
                print("card image skipped", p["name"], str(ex)[:60])
        ranked = [p for p in ranked if p.get("card")]
        if len(ranked) < 10:
            state["_fallback"] = "versus"  # label it as what it is, never "Top 10"
            return render_versus(next_pair(latest, state, pool), fresh)
        # 14 Dec: title said "ST/RW/LW/CAM" but the picture "TOP 10 ALL" (Gemini monitor caught it): same plain word on both
        label = next((n for n, g in (("Attackers", "ST CF LW RW LM RM CAM"), ("Midfielders", "CM CAM CDM LM RM"), ("Defenders", "CB LB RB LWB RWB"))
                      if set(poss) <= set(g.split())), "/".join(poss)) if len(poss) > 1 else pos
        if stat.startswith("PS_"):
            label = "players"  # "Top 10 players by Trickster PlayStyle"
        post = {"id": "slot", "type": "top10", "position": "ICONS" if icons else "PLAYERS" if label == "players" else label.upper(), "title": f"by {STAT_NAME[stat]}", "subtitle": "latest cards",
                "players": [{"name": p["name"], "card": p["card"], "ovr": p.get("ovr"), "pos": p.get("pos"),
                             "stat": f"{"Lv." if stat.startswith("PS_") else stat + " "}{val(p)}"} for p in ranked]}
        if icons:
            label = "Icon " + label
        # numbered series ("Part 12", no '#': captions.polish would turn "#12" into a hashtag); owner's idea 5, 10 Nov
        from fmm.poster import LOG as poster_log
        log = json.loads(poster_log.read_text(encoding="utf-8")) if poster_log.exists() else []
        num = 1 + sum(1 for e in log if e.get("type") == "statrank" and e.get("kind") != "reel")
        br = slot_now() == "0700"  # 07:00 BDT = 22:00 in Brazil, our #1 Instagram country (24%, Meta audit 10 Nov)
        stars = f"{ranked[0]['name']}, {ranked[1]['name']} & more"  # 22 Nov upgrade: names in the title (search, Fc Messi style)
        caption = (f"Top 10 {label} by {STAT_NAME[stat]}: {stars} 🏆🔥 Part {num}\n\nFC Mobile, 120+ OVR cards only:\n\n"
                   + "\n".join(f"{i}. {p['name']} ({p['ovr']} {p['pos']}): {"Lv." if stat.startswith("PS_") else stat + " "}{val(p)}"
                               for i, p in enumerate(ranked, 1))
                   + "\n\nWho's missing from this list? 👇"
                   + ("\n🇧🇷 Quem ficou de fora? Comenta aí 👇" if br else "")
                   + "\n\n" + (TAGS.replace("#FMM", "#FCMobileBrasil #FMM") if br else TAGS))
        try:  # 22 Nov upgrade: Instagram carousel = the list + 3 slides of big cards (carousels got 5-10x our posts)
            from fmm.attacks import row_slide
            lab = lambda p: f"{'Lv.' if stat.startswith('PS_') else stat + ' '}{val(p)}"
            slides = [row_slide(t, f"TOP 10 {label} BY {STAT_NAME[stat]}".upper(), ranked[a:b], OUT / f"top10_{k}.png",
                                labels=[lab(p) for p in ranked[a:b]])
                      for k, (t, a, b) in enumerate((("TOP 3", 0, 3), ("4 TO 7", 3, 7), ("8 TO 10", 7, 10)))]
            (OUT / "carousel.json").write_text(json.dumps(["slot.png"] + [f.name for f in slides]), encoding="utf-8")
        except Exception as ex:  # no carousel -> the normal photo + Reel
            print("top 10 carousel skipped:", str(ex)[:120])
    elif ctype == "podium":  # owner 18 Dec: Top 3 of one position by OVR on a podium, position rotates daily
        from fmm import cardstats, fmf
        poss = ["ST", "CB", "CAM", "LW", "GK", "CDM", "RW", "CM", "LB", "RB"]
        pos = poss[dt.date.today().toordinal() % len(poss)]
        allc = [c for c in confirmed_only({c["id"]: c for c in cardstats.load()}).values() if c.get("pos") == pos and c.get("name")]
        top, seen = [], set()
        for c in sorted(allc, key=lambda c: (-c["ovr"], -sum(c.get("face", {}).values()))):
            if c["name"] not in seen:
                seen.add(c["name"]); top.append(c)
        top = top[:3]
        for c in top:
            path = renderz.CARDS / f"{c['id']}.png"
            if not path.exists():
                renderz.CARDS.mkdir(parents=True, exist_ok=True)
                fmf.build_card({**c, "layout": {}, "colors": {}}).save(path)
            c["card"] = str(path)
        post = {"id": "slot", "type": "podium", "title": f"Top 3 {pos} in FC Mobile", "subtitle": "best cards right now",
                "cards": [c["card"] for c in top], "names": [c["name"] for c in top]}
        caption = (f"Top 3 {pos} in FC Mobile right now 🏆\n\n" + "\n".join(f"{i}. {c['ovr']} {c['name']}" for i, c in enumerate(top, 1))
                   + "\n\nWho is YOUR number 1? 👇\n\n" + TAGS)
    elif ctype == "choose" and toty.due(f"{dt.date.today().isoformat()}-{slot_now()}"):
        post, caption = toty.build(toty.PLAN[f"{dt.date.today().isoformat()}-{slot_now()}"])
    elif ctype == "choose":  # 17:00 "Choose 1": 4 cards of one position, 122+; defenders/attackers/midfielders by day
        day = dt.date.today().toordinal()
        groups = [["CB", "LB", "RB"], ["ST", "LW", "RW"], ["CM", "CAM", "CDM"]]
        g = groups[day % 3]
        four = []
        try:  # cards listed on both FC Mobile Forum and FC Mobile Squad = cross-checked
            from fmm import shards, fmf
            cards = shards.forum_cards()
            ok = shards.prices(cards)
            seen, pool2 = set(), []
            for c in cards:
                k = (shards.norm(c["player_name"]), c["ovr"], c["position"])
                if k in ok and c["ovr"] >= 122 and k not in seen:
                    seen.add(k)
                    art = c.get("card") or {}
                    pool2.append({"id": f"s{c['id']}", "name": c["player_name"], "ovr": c["ovr"], "pos": c["position"],
                                  "img_player": art.get("playerImage") or c.get("player_card"),
                                  "img_bg": art.get("cardArtBackgroundUrl"), "layout": {}, "colors": {}})
        except Exception as ex:
            print("choose-1 cards unavailable:", str(ex)[:100])
            pool2 = []
        for pos in g[(day // 3) % 3:] + g[:(day // 3) % 3]:  # today's position first, then the rest of the group
            cands = [p for p in pool2 + have if p.get("pos") == pos and (p.get("ovr") or 0) >= 122]
            cands = list({p["name"]: p for p in cands}.values())  # one card per player
            recent = (dt.datetime.now(dt.UTC) - dt.timedelta(days=21)).strftime("%Y-%m-%d")
            new3 = sorted((p for p in cands if (p.get("added") or "") >= recent), key=lambda p: -(p.get("ovr") or 0))
            if len(cands) >= 3:  # owner 9 Dec: 3 newest cards (max 3 weeks old) of one position, react to pick
                four = new3[:3] if len(new3) >= 3 else random.Random(day).sample(cands, 3)
                for p in four:
                    path = renderz.CARDS / f"{p['id']}.png"
                    if not p.get("card") and not path.exists():
                        renderz.CARDS.mkdir(parents=True, exist_ok=True)
                        fmf.build_card(p).save(path)
                    p["card"] = p.get("card") or str(path)
                break
        if not four:
            return render_versus(next_pair(latest, state, pool), fresh)
        post = {"id": "slot", "type": "pick3", "title": "Pick one",
                "subtitle": f"{'/'.join(str(o) for o in sorted({p['ovr'] for p in four}, reverse=True))} OVR {pos}",
                "cards": [p["card"] for p in four], "names": [p["name"] for p in four]}  # owner 9 Dec: react-to-pick layout (love / wow / haha)
        caption = (f"Choose 1 {pos}: you can only pick ONE 🤔\n\n"
                   + "\n".join(f"{e} {p['ovr']} {p['name']}" for e, p in zip(["❤️", "😮", "😆"], four))
                   + "\n\nReact with your pick and tell me why 👇\n\n" + TAGS)
    elif ctype == "pick3":  # Pick one of 3 cards from the same event (ref: pick_one_react.png)
        used = set(state.get("used_photo", []))
        by_prog = {}
        for p in latest:
            if str(p["id"]) not in used:
                by_prog.setdefault(p.get("program") or "", []).append(p)
        prog, cards = max(by_prog.items(), key=lambda kv: len(kv[1])) if by_prog else ("", latest)
        three = sorted(cards, key=lambda p: -(p.get("ovr") or 0))[:3]
        for p in three:
            p["card"] = p.get("card") or ensure_card(p, fresh)
            state.setdefault("used_photo", []).append(str(p["id"]))
        three = [p for p in three if p.get("card")]
        if len(three) < 3:
            return render_versus(next_pair(latest, state, pool), fresh)
        ev = program_name(prog)
        post = {"id": "slot", "type": "pick3", "title": "Pick one", "subtitle": f"{three[0]['ovr']} OVR {ev}",
                "cards": [p["card"] for p in three], "names": [p["name"] for p in three]}
        caption = (f"🎁 You can only pick ONE {ev} card:\n\n❤️ {three[0]['ovr']} {three[0]['name']}\n"
                   f"😮 {three[1]['ovr']} {three[1]['name']}\n😆 {three[2]['ovr']} {three[2]['name']}\n\n"
                   f"Which one and why? 👇\n\n" + TAGS)
    elif ctype == "ubsl":  # owner 9 Dec: "Use 1 · Bench 1 · Sell 1 · Loan 1", 4 newest cards of one position (2x2)
        feat = json.loads((ROOT / "content" / "featured.json").read_text(encoding="utf-8"))
        poss = ["RW", "LW", "ST", "CAM", "CM", "CDM", "CB", "LB", "RB"]
        pos = feat.get("ubsl_pos", {}).get(dt.date.today().isoformat()) or poss[dt.date.today().toordinal() % len(poss)]
        four = [p for p in have if p.get("pos") == pos and (p.get("ovr") or 0) >= 118][:4]  # have = newest first
        if len(four) < 4:
            four = [p for p in have if (p.get("ovr") or 0) >= 118][:4]
            pos = "NEW"
        post = {"id": "slot", "type": "choose4", "plain": True, "title_size": 50, "title": "Use 1 · Bench 1 · Sell 1 · Loan 1",
                "subtitle": f"Newest {pos} cards", "footer": "COMMENT: USE ___ BENCH ___ SELL ___ LOAN ___",
                "cards": [p["card"] for p in four]}
        caption = (f"Use 1, bench 1, sell 1, loan 1 👀 {pos} edition\n\n" + " · ".join(f"{p['name']} {p['ovr']}" for p in four)
                   + "\n\nComment your 4 answers, who are you SELLING? 👇\n\n" + TAGS)
    else:  # meme
        cand = sorted([p for p in latest if p.get("card") or ensure_card(p, fresh)], key=lambda p: -(p.get("ovr") or 0))
        p = cand[0] if cand else have[0]
        p["card"] = p.get("card") or ensure_card(p, fresh)
        top, bottom = rnd.choice(MEMES)
        post = {"id": "slot", "type": "meme", "top": top.format(**p), "bottom": bottom.format(**p), "card": p["card"]}
        caption = f"😂 Be honest… who else? 👇\n\n{TAGS} #FCMobileMemes"
    media = brand.render(post, OUT)
    return media, caption


def post():
    from fmm import poster
    m = json.loads((OUT / "manifest.json").read_text(encoding="utf-8"))
    built = dt.datetime.fromisoformat(m["built"]) if m.get("built") else None
    if built and (dt.datetime.now() - built.replace(tzinfo=None)).total_seconds() > 3 * 3600:
        raise RuntimeError(f"stale build from {m['built']}: not reposting an old post")  # never post leftovers
    caption = (OUT / "caption.txt").read_text(encoding="utf-8")
    kind = "reel" if m["media"].endswith(".mp4") else "photo"
    car = OUT / "carousel.json"
    if car.exists():  # Monday Budget XI: all 4 images as one swipe post
        files = [OUT / f for f in json.loads(car.read_text(encoding="utf-8"))]
        clean = files[0].with_name("clean_" + files[0].name)  # the Reel has its own badge: make it from the slide without the follower pill
        shutil.copy(files[0], clean)
        print("posted", poster.post_carousel(files, caption, m.get("type")))
        try:  # 22 Nov upgrade: carousel on FB + IG, and its first slide as a Reel too (YouTube Shorts + Reels tab)
            from fmm import reel as reelmod
            r = reelmod.make_reel(clean, seconds=7 if m.get("type") == "statrank" else 8, kind=m.get("type"))
            print("carousel reel", poster.post("reel", r, caption, "both", m.get("type"), _stamp=False))
            post_trial(r, caption, m.get("type"))
        except Exception as ex:
            print("carousel reel skipped:", str(ex)[:150])
        return
    hk = json.loads((OUT / "hooks.json").read_text()) if (OUT / "hooks.json").exists() else {}
    res = poster.post(kind, OUT / m["media"], caption, "both", m.get("type"),  # type feeds the weekly growth loop
                      extra={**({"hook_style": hk["main"]} if "main" in hk else {}),
                             **{k: m[k] for k in ("stop", "stop_id", "stop_name") if k in m}} or None)
    print("posted", res)
    trial = OUT / "trial_caption.txt"
    if not (kind == "reel" and trial.exists()):  # review Reels have their own hook test below
        post_trial(res.get("reel_file") or (OUT / m["media"] if kind == "reel" else None), caption, m.get("type"))
    # owner (10 Nov): review stats photo dropped (under 100 views each); review Reels post alone
    if TRIALS and kind == "reel" and trial.exists():  # hook test; a failure here never affects the main post
        try:
            from fmm.captions import polish
            t = polish(trial.read_text(encoding="utf-8"))
            hk = json.loads((OUT / "hooks.json").read_text()) if (OUT / "hooks.json").exists() else {}
            poster.log({"kind": "reel", "file": str(OUT / m["media"]), "type": f"{m.get('type')}_trial",
                        "hook": t.splitlines()[0], "hook_style": hk.get("trial"),
                        "instagram": poster.ig_reel(OUT / m["media"], t, trial=True)})
            print("trial reel posted:", t.splitlines()[0])
        except Exception as ex:
            print("trial reel skipped:", str(ex)[:150])


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "build":
        build(a[1] if len(a) > 1 else "1300")
    elif a and a[0] == "post":
        post()
