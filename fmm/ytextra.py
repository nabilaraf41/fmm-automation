"""YouTube-only extra Shorts (owner 22 Nov: 10M Shorts views for YPP before January).
Stop-game is our best YouTube Short (12.7K vs 1-3K for the rest), so 2 extra a day go to YouTube only, at 10:00 and
15:00 BDT, with famous stars (people search their names). Instagram/Facebook volume stays as planned (6 a day).
"""
import datetime as dt, json, shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "output" / "ytextra"
HOURS = ()  # owner 12 Dec: 10+ posts a day are too many -> 10:00 and 15:00 dropped, only the two night_window ones stay
QUOTA = 20  # uploads cost ~100 units since Dec 2025; 10+ a day worked


def night_window(now):
    """Own windows outside quiet(), 80 min so a ~55 min run always hits them (owner 12 Dec: cover the high-pay countries):
    "eu" 01:00-02:19 BDT = 6-7:30 PM UK, 7-8:30 PM Germany / France / Spain; "us" 04:00-05:19 BDT = 7 PM Brazil."""
    m = now.hour * 60 + now.minute
    # owner 17 Dec: "usa" 10:00-11:19 BDT = 11 PM New York, 8 PM Los Angeles (USA fell from YT #1 to #3)
    return "eu" if 60 <= m < 140 else "us" if 240 <= m < 320 else "usa" if 600 <= m < 680 else None  # owner 17 Dec: 3-hour grid 1/4/7/10/13/16/19/22


def due_count(now, log):
    """(stop games done, stop games due). Each night window counts alone: a missed one is never caught up at 10:00 (12 Dec)."""
    today, w = now.strftime("%Y-%m-%d"), night_window(now)
    lo, hi = {"eu": ("01", "03"), "us": ("04", "06"), "usa": ("10", "12")}.get(w, ("07", "21"))
    done = sum(1 for e in log if e.get("at", "")[:10] == today and lo <= e["at"][11:13] < hi
               and (e.get("type") in ("yt_stopgame", "stopgame") or e.get("stop") == "redo"))  # reposts count too (3 Dec: they ran hourly)
    return done, 1 if w else sum(1 for h in HOURS if now.hour >= h)


def post_due(now):
    from fmm import poster, slots, motion, youtube
    log = json.loads(poster.LOG.read_text(encoding="utf-8")) if poster.LOG.exists() else []
    done_today, due = due_count(now, log)
    if night_window(now) == "usa" and f"{now:%Y-%m-%d}-1000" in slots.load_state().get("force", {}):
        return None  # owner 17 Dec: a one-off 10:00 post replaces the US stop game that day
    if done_today >= due or now.hour >= 22:
        return None
    # YouTube API quota: ~6 uploads per Pacific day (resets 14:00 BDT). Only use spare quota, never the main slots'.
    reset = now.replace(hour=14, minute=0, second=0, microsecond=0)
    if now < reset:
        reset -= dt.timedelta(days=1)
    used = sum(1 for e in log if e.get("youtube") and e.get("at", "") >= reset.strftime("%Y-%m-%d %H:%M:%S"))
    mains_left = sum(1 for h in (17, 19, 22, 31, 37) if reset + dt.timedelta(hours=h - 14) > now)  # 17 19 22 07 13
    if used + mains_left + 1 > QUOTA:
        print(f"youtube extra skipped: quota ({used} used, {mains_left} main Shorts still to come)")
        return None
    fresh, db, _ = slots.latest_players()
    pool = sorted(fresh.values(), key=lambda x: -(x.get("ovr") or 0))
    target, kind_ = slots.stop_target(list(db.values()) + pool, famous_only=True, brazil=night_window(now) == "us")  # owner 4 Dec: extras = world-famous players; 22:00 keeps new cards first
    others = slots.stop_others(target, list(db.values()) + pool)  # owner 30 Nov: famous cards, never empty
    name = f"{target['ovr']} {slots.SAY.get(target['name'], target['name']).upper()}"
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    reel = {"id": "slot", "outro": False, "voice": "stopgame",
            "cover": {"subject": target["card"], "text": "CAN YOU\nSTOP ON HIM?", "sub": name, "color": "gold"},
            "scenes": [{"scene": "stopgame", "target": name, "target_card": target["card"], "cards": others}]}
    media = motion.render_reel(reel, OUT)
    say = slots.SAY.get(target["name"], target["name"])
    if kind_ == "again":  # repost of a winner: a new title, never the same one twice
        caption = (f"Can you stop on {say} {target['ovr']}? Most people fail 😤\n\nComment how many tries it took 👇\n\n"
                   "#FCMobile #FIFAMobile #EAFC #Shorts #FMM")
    else:
        caption = (f"Can you stop on {say} {target['ovr']}? 🤔\n\nPause on him and comment how many tries it took 👇\n\n"
                   "#FCMobile #FIFAMobile #EAFC #Shorts #FMM")
    stop = {"stop": kind_, "stop_id": str(target["id"]), "stop_name": f"{target['ovr']} {target['name']}"}
    w = night_window(now)
    if kind_ == "redo":  # missed stop games (2 Dec) go everywhere
        return poster.post("reel", media, caption, "both", "stopgame", extra=stop)
    if w == "usa":  # US evening: IG + YT + FB (daytime here, no night fuse needed)
        return poster.post("reel", media, caption, "both", "stopgame", extra=stop)
    if w == "us":  # 12 Dec: ~05:30 = Brazil 8:30 PM, our #1 Instagram country: IG + YT; its FB place stays free for 22:00
        poster.NIGHT_OK = True
        try:
            return poster.post("reel", media, caption, "both", "stopgame", extra={**stop, "skip": ["facebook"]}, skip=["facebook"])
        finally:
            poster.NIGHT_OK = False
    vid = youtube.upload(media, caption)[0]
    try:
        youtube.add_to_playlist(vid, "stopgame")
    except Exception as ex:
        print("playlist skipped:", str(ex)[:100])
    poster.log({"kind": "reel", "file": str(media), "type": "yt_stopgame", "youtube": vid, "caption": caption[:300],
                "stop": kind_, "stop_id": str(target["id"]), "stop_name": f"{target['ovr']} {target['name']}"})
    return vid
