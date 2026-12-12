"""YouTube-only extra Shorts (owner 22 Nov: 10M Shorts views for YPP before January).
Stop-game is our best YouTube Short (12.7K vs 1-3K for the rest), so 2 extra a day go to YouTube only, at 10:00 and
15:00 BDT, with famous stars (people search their names). Instagram/Facebook volume stays as planned (6 a day).
"""
import datetime as dt, json, shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "output" / "ytextra"
HOURS = (10, 15)  # owner 4 Dec: 2 a day again, famous stars only (22 Nov level: avg 13K; 9-11/day on 3 Dec was too many) # 3 Dec: 9-11 Shorts/day cannibalised (extras fell to 30-1K views) -> 1 extra a day  # 24 Nov stats: YouTube-only stop game = our best Short (avg 13K, best 32K)
QUOTA = 20  # uploads cost ~100 units since Dec 2025; 10+ a day worked


def us_evening(now):
    """05:00-06:19 BDT = 6-7:19 PM US East / Canada (owner 11 Dec). 80 min, so a ~55 min run always hits it; 40 min clear of 07:00."""
    return 5 * 60 <= now.hour * 60 + now.minute < 6 * 60 + 20


def due_count(now, log):
    """(stop games done, stop games due). The US one counts alone: a missed one is never caught up at 10:00 (12 Dec)."""
    today, early = now.strftime("%Y-%m-%d"), us_evening(now)
    done = sum(1 for e in log if e.get("at", "")[:10] == today
               and ("05" <= e["at"][11:13] < "07" if early else "07" <= e["at"][11:13] < "21")
               and (e.get("type") in ("yt_stopgame", "stopgame") or e.get("stop") == "redo"))  # reposts count too (3 Dec: they ran hourly)
    return done, 1 if early else sum(1 for h in HOURS if now.hour >= h)


def post_due(now):
    from fmm import poster, slots, motion, youtube
    log = json.loads(poster.LOG.read_text(encoding="utf-8")) if poster.LOG.exists() else []
    done_today, due = due_count(now, log)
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
    target, kind_ = slots.stop_target(list(db.values()) + pool, famous_only=True)  # owner 4 Dec: extras = world-famous players; 22:00 keeps new cards first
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
    if kind_ == "redo" or done_today >= 1:  # owner 6 Dec: 2nd stop game a day (15:00) goes everywhere, not YouTube only
        return poster.post("reel", media, caption, "both", "stopgame", extra=stop)  # (also redo: missed stop games, 2 Dec)
    vid = youtube.upload(media, caption)[0]
    try:
        youtube.add_to_playlist(vid, "stopgame")
    except Exception as ex:
        print("playlist skipped:", str(ex)[:100])
    poster.log({"kind": "reel", "file": str(media), "type": "yt_stopgame", "youtube": vid, "caption": caption[:300],
                "stop": kind_, "stop_id": str(target["id"]), "stop_name": f"{target['ovr']} {target['name']}"})
    return vid
