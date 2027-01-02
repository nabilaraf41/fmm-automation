"""The 2-hourly cloud run (.github/workflows/codes.yml, every 2 hours at :05).

1. Due slot: if a slot time (07:00/13:00/16:00/22:00 BDT) has passed in the last 5 hours and wasn't posted,
   build it and post it now. GitHub cron can be late or skip runs, so every slot is caught up by the next run.
2. New-player drops and redeem codes (extra posts).
Safe to run any number of times: featured.json "done_slots", codes_state.json and posted.json stop repeats.
"""
import datetime as dt
import json, os, sys
import time
from fmm import codes, poster, slots

BDT = dt.timezone(dt.timedelta(hours=6))
CATCH_UP = dt.timedelta(hours=5)  # 2-hourly runs: still covered if one run is skipped
EARLY = dt.timedelta(minutes=75)  # owner: post exactly on time, so start early, build, then wait for the slot


def due_slot(now, done):
    """Latest slot whose time passed within CATCH_UP and isn't in done -> (key, slot) or None."""
    # 24 Nov: a MISSED slot (time already passed) goes before an upcoming one built early; the 07:00 Top 10 was
    # lost when its run died and the 11:52 run chose to wait for 13:00 instead
    for early in (False, True):
        for back in range(2):  # today and yesterday (00:30 belongs to the next calendar day)
            day = (now - dt.timedelta(days=back)).date()
            forced = {k[11:] for k in slots.load_state().get("force", {}) if k[:10] == str(day) and len(k) == 15}  # one-off slots (17 Dec)
            for slot in sorted(set(slots.SLOTS) | forced, reverse=True):
                t = dt.datetime.combine(day, dt.time(int(slot[:2]), int(slot[2:])), BDT)
                key = f"{day}-{slot}"
                ok = (t - EARLY <= now < t) if early else (t <= now < t + CATCH_UP)
                if ok and key not in done:
                    return key, slot
    return None


def save_daily_views():
    """content/daily_views.json {BDT date: {ig, fb, fb_day, yt_total}}; YouTube today = yt_total minus yesterday's."""
    import requests
    from fmm import youtube
    t = dt.datetime.now(BDT)
    mid = int(dt.datetime.combine(t.date(), dt.time(), BDT).timestamp())
    g, k = "https://graph.facebook.com/v21.0/", poster.E["META_PAGE_TOKEN"]
    ig = requests.get(g + poster.E["IG_USER_ID"] + "/insights", timeout=30, params={"metric": "views", "period": "day",
        "metric_type": "total_value", "since": mid, "until": int(t.timestamp()), "access_token": k}).json()
    fb = requests.get(g + poster.E["META_PAGE_ID"] + "/insights", timeout=30, params={"metric": "page_media_view", "period": "day",
        "since": int(t.timestamp()) - 2 * 86400, "until": int(t.timestamp()), "access_token": k}).json()
    fbv = [v for d in fb["data"] for v in d["values"]][-2]  # last full Facebook day (it ends 14:00 BDT)
    yt = youtube.service().channels().list(mine=True, part="statistics").execute()["items"][0]["statistics"]
    p = slots.ROOT / "content" / "daily_views.json"
    d = json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}
    d[t.date().isoformat()] = {"ig": ig["data"][0]["total_value"]["value"] if ig["data"] else 0,  # Instagram gives no number for today before 14:00 BDT
                               "fb": fbv["value"], "fb_day": fbv["end_time"][:10],
                               "yt_total": int(yt["viewCount"]), "at": t.strftime("%H:%M")}
    p.write_text(json.dumps(dict(sorted(d.items())[-15:]), indent=1), encoding="utf-8")


def save_social():
    """content/social.json for the website: follower counts + the latest Instagram posts with their public links."""
    import requests
    from fmm import youtube
    g, k = "https://graph.facebook.com/v21.0/", poster.E["META_PAGE_TOKEN"]
    get = lambda path, **p: requests.get(g + path, timeout=30, params={**p, "access_token": k}).json()
    ig = get(poster.E["IG_USER_ID"], fields="followers_count")["followers_count"]
    fb = get(poster.E["META_PAGE_ID"], fields="followers_count")["followers_count"]
    yt = int(youtube.service().channels().list(mine=True, part="statistics").execute()["items"][0]["statistics"]["subscriberCount"])
    posts = [{"id": m["id"], "url": m["permalink"], "text": (m.get("caption") or "").split("\n")[0][:90]}
             for m in get(poster.E["IG_USER_ID"] + "/media", fields="id,permalink,caption", limit=12)["data"]]
    (slots.ROOT / "content" / "social.json").write_text(json.dumps(
        {"followers": {"instagram": ig, "facebook": fb, "youtube": yt}, "instagram": posts}, indent=1, ensure_ascii=False), encoding="utf-8")


EXTRA_HOURS = (20,)  # owner 17 Dec: 3-hour grid; 10:00 is the US stop game, 15:00 is too close to 16:00


def may_post_extra(t, log, done):
    """Extras (leak, shard cost, family, green screen) only use the freed times ~10:00, ~15:00, ~20:00 BDT (owner 12 Dec),
    40+ min after the last post and 40+ min before the next slot. 80 min each, so a ~55 min run always hits them."""
    if not any(h * 60 <= t.hour * 60 + t.minute < h * 60 + 80 for h in EXTRA_HOURS):
        return False
    since = (t - dt.timedelta(minutes=40)).strftime("%Y-%m-%d %H:%M:%S")
    if any(e.get("at", "") >= since for e in log[-30:]):
        return False
    due = due_slot(t, done)
    if not due:
        return True
    s = dt.datetime.combine(dt.date.fromisoformat(due[0][:10]), dt.time(int(due[1][:2]), int(due[1][2:])), BDT)
    return s - t >= dt.timedelta(minutes=40)


def stopped_slot(key, why):
    """Skip = done for good; pause = no try used up (the bot marks posts missed during a pause as skipped on Resume)."""
    st = slots.load_state()
    st.get("slot_tries", {}).pop(key, None)
    if why == "skip":
        st.setdefault("done_slots", {})[key] = "skipped by the owner"
    slots.STATE.write_text(json.dumps(st, indent=1, ensure_ascii=False), encoding="utf-8")
    print("slot", key, "stopped by the owner:", why)


def run_slot(now):
    st = slots.load_state()
    done = st.setdefault("done_slots", {})
    due = due_slot(now, done)
    if not due:
        print("no slot due")
        return
    key, slot = due
    tries = st.setdefault("slot_tries", {}).get(key, 0)
    if tries >= 2:  # failed twice: give up on this one rather than risk a half-posted duplicate
        done[key] = "gave up"
        slots.STATE.write_text(json.dumps(st, indent=1, ensure_ascii=False), encoding="utf-8")
        return
    st["slot_tries"][key] = tries + 1
    slots.STATE.write_text(json.dumps(st, indent=1, ensure_ascii=False), encoding="utf-8")
    from fmm import botlink
    if stop := botlink.stopped(key):  # owner's Telegram bot (2 Jan)
        return stopped_slot(key, stop)
    print("posting slot", key)
    if slots.build(slot) == "skip":  # weak Reel slot: nothing posts, marked done so later runs don't retry it
        st = slots.load_state()
        st.setdefault("done_slots", {})[key] = "skipped (nothing strong)"
        st.get("slot_tries", {}).pop(key, None)
        slots.STATE.write_text(json.dumps(st, indent=1, ensure_ascii=False), encoding="utf-8")
        return
    t = dt.datetime.combine(dt.date.fromisoformat(key[:10]), dt.time(int(slot[:2]), int(slot[2:])), BDT)
    wait = (t - dt.datetime.now(BDT)).total_seconds()
    if wait > 0:  # built early: hold it until the exact slot time
        m = json.loads((slots.OUT / "manifest.json").read_text(encoding="utf-8"))
        botlink.preview(slots.OUT / m["media"], (slots.OUT / "caption.txt").read_text(encoding="utf-8"), key)
        wait = max(0, (t - dt.datetime.now(BDT)).total_seconds())
        print(f"built, waiting {wait / 60:.0f} min for {slot}")
        time.sleep(wait)
        if stop := botlink.stopped(key):  # he tapped Skip or Pause after the preview
            return stopped_slot(key, stop)
    slots.post()
    st = slots.load_state()  # build() updated the state file
    st.setdefault("done_slots", {})[key] = now.isoformat(timespec="minutes")
    st["done_slots"] = dict(list(st["done_slots"].items())[-40:])
    st.get("slot_tries", {}).pop(key, None)
    slots.STATE.write_text(json.dumps(st, indent=1, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    # self-check of the catch-up rule
    _n = dt.datetime(2026, 11, 1, 7, 40, tzinfo=BDT)
    assert due_slot(_n, {}) == ("2026-11-01-0700", "0700")
    assert due_slot(_n, {"2026-11-01-0700": 1}) is None
    assert due_slot(dt.datetime(2026, 11, 1, 1, 30, tzinfo=BDT), {}) == ("2026-10-31-2200", "2200")
    assert due_slot(dt.datetime(2026, 11, 1, 12, 30, tzinfo=BDT), {}) == ("2026-11-01-1300", "1300")  # early start
    assert due_slot(dt.datetime(2026, 11, 1, 14, 30, tzinfo=BDT), {"2026-11-01-1300": 1}) is None
    assert due_slot(dt.datetime(2026, 11, 24, 11, 52, tzinfo=BDT), {}) == ("2026-11-24-0700", "0700")  # missed first

    _d = {"2026-12-02-1600": 1, "2026-12-02-1900": 1, "2026-12-02-1300": 1}
    _t = lambda h, m: dt.datetime(2026, 12, 2, h, m, tzinfo=BDT)
    assert not may_post_extra(_t(17, 3), [{"at": "2026-12-02 17:01:45"}], _d)
    assert may_post_extra(_t(20, 52), [{"at": "2026-12-02 19:02:23"}], _d)
    assert not may_post_extra(_t(22, 2), [], _d) and not may_post_extra(_t(1, 20), [], _d)
    assert not may_post_extra(_t(15, 45), [{"at": "2026-12-02 13:02:28"}], {"2026-12-02-1300": 1})
    assert not may_post_extra(_t(16, 30), [], {"2026-12-02-1300": 1})

    # owner rule: only the cloud posts. A PC run (even "--help") posted the 8 Nov leak by mistake, so refuse here.
    if os.environ.get("GITHUB_ACTIONS") != "true":
        sys.exit("run_cloud posts for real: it only runs on GitHub Actions (owner rule: never post from the PC)")
    now = dt.datetime.now(BDT)
    from fmm import botlink
    ctl = botlink.control()
    if ctl.get("paused"):
        print("paused by the owner (Telegram bot): nothing posts")
        sys.exit(0)
    skipped = lambda hhmm: f"{now:%Y-%m-%d}-{hhmm}" in ctl.get("skip", [])
    # long video first: run_slot may wait up to an hour for the next slot, and the job has a 100-minute limit
    try:  # one long YouTube video a day from Drive 'long …' files (watch hours for the Partner Program)
        from fmm import inbox
        v = None  # owner 22 Dec: long videos dropped (~48 views); back on: inbox.post_long()
        if v:
            print("long video uploaded:", v)
        from fmm import ready
        v = None if skipped("2000") else ready.post_long(now)  # owner 28 Dec: finished pack videos made on the PC, on their date
        if v:
            print("ready long video uploaded:", v)
        v = inbox.post_full()
        if v:
            print("full video uploaded:", v)
    except Exception as ex:
        print("long video skipped:", str(ex)[:150])
    def quiet():  # owner 3 Dec: no weird times, no bunches (17:01/17:03/17:05): extras only 10:00-21:29, 40+ min from any other post
        t = dt.datetime.now(BDT)
        lg = json.loads(poster.LOG.read_text(encoding="utf-8")) if poster.LOG.exists() else []
        return may_post_extra(t, lg, slots.load_state().get("done_slots", {}))

    def extra_ok():  # owner 22 Nov upgrade: ONE extra post a day (leak / goal / special / meme), 10:00-21:59 BDT only
        from fmm import poster as _p
        today = now.strftime("%Y-%m-%d")
        lg = json.loads(_p.LOG.read_text(encoding="utf-8")) if _p.LOG.exists() else []
        return quiet() and not any(e.get("type") in ("leak", "goal_reel", "atb_meme", "shardcost", "teaser") and e.get("at", "")[:10] == today for e in lg)

    try:  # Tuesday (or Wednesday): EA's teaser of next week's players -> "Guess who's coming?" (the day's extra post)
        from fmm import teaser
        t = None  # owner 9 Dec: teaser off (92 views, lowest type)
        if t:
            print("teaser posted:", t)
    except Exception as ex:
        print("teaser skipped:", str(ex)[:150])
    try:  # Thursday (or Friday) 15:00: this week's new players with their shard cost (it is that day's extra post)
        from fmm import shardcost
        sc = None  # owner 22 Dec: 8 PM extra dropped (Thursday green screen stays)
        if sc:
            print("shard cost posted:", sc)
    except Exception as ex:
        print("shard cost skipped:", str(ex)[:150])
    try:  # leaks / predictions made on the PC (content/leaks.json): one a day from 11:00 BDT, photo + Reel
        from fmm import leaks
        m = None  # owner 22 Dec: 8 PM extra dropped
        if m:
            print("leak posted:", m)
    except Exception as ex:
        print("leak skipped:", str(ex)[:150])
    try:  # weekly: re-read who accepts which collab invites -> next posts invite the best-fit partners
        from fmm import collabs, poster as _p
        if collabs.stale():
            collabs.refresh(_p.TOKEN, json.loads(_p.LOG.read_text(encoding="utf-8")))
            print("collab stats refreshed")
    except Exception as ex:
        print("collab stats skipped:", str(ex)[:150])
    try:  # goal Reels made on the PC from owner-confirmed goals (assets/goal_reels): one a day
        from fmm import goalreel
        g = None  # 30 Nov stats: goal Reels avg 796 views (weakest) -> off; the stop game extra takes the views
        if g:
            print("goal reel posted:", g)
    except Exception as ex:
        print("goal reel skipped:", str(ex)[:150])
    try:  # owner's "ATB Meme" (content/atb_meme.json queue): one a day from 15:00 BDT, photo + Reel
        from fmm import atbmeme
        m = None  # owner 9 Dec: ATB meme off (~430 views, 0 follows in 14 days)
        if m:
            print("atb meme posted:", m)
    except Exception as ex:
        print("atb meme skipped:", str(ex)[:150])
    try:  # 22 Nov: 2 extra YouTube-only stop-game Shorts a day (10:00 + 15:00) for the 10M Shorts views goal
        from fmm import ytextra
        w = {"eu": "0100", "us": "0400", "usa": "1000", "eve": "1900"}.get(ytextra.night_window(now))
        y = ytextra.post_due(now) if (quiet() or w) and not skipped(w) else None  # 12 Dec: quiet() blocked the US slot
        if y:
            print("youtube extra short:", y)
    except Exception as ex:
        print("youtube extra skipped:", str(ex)[:150])
    try:  # owner 2 Dec: "CR7 vs CR7 JR" silhouette concept, own slot Sat 20:30 (not the daily extra)
        from fmm import family
        fm = None  # owner 22 Dec: father vs son dropped (312 views)
        if fm:
            print("family concept posted:", fm)
    except Exception as ex:
        print("family concept skipped:", str(ex)[:150])
    try:  # owner 9 Dec: green-screen meme Reel with a card, 20:00 BDT daily (Thursday = box reveal of the new card)
        from fmm import greenscreen
        gs = greenscreen.post_due(now) if quiet() and now.weekday() == 3 and not skipped("2000") else None  # owner 12 Dec: fewer posts -> Thursday box reveal only
        if gs:
            print("green screen posted:", gs)
    except Exception as ex:
        print("green screen skipped:", str(ex)[:150])
    try:  # owner 2 Dec: old FIFA Mobile card battles (made on the PC), own slot Wed 20:30
        from fmm import oldcards
        oc = None  # owner 11 Dec: old cards dropped (median 760 views, weakest formats)
        if oc:
            print("old card battle posted:", oc)
    except Exception as ex:
        print("old card battle skipped:", str(ex)[:150])
    try:  # after the extras: it may wait 75 min for its time, and extras must not come out right behind it
        run_slot(now)
    except Exception as ex:
        print("slot failed (next hourly run retries):", str(ex)[:200])
    if botlink.control().get("paused"):  # paused while the slot was waiting
        print("paused by the owner (Telegram bot)")
        sys.exit(0)
    try:  # comment 🙌 -> DM with the codes page (our own ManyChat); before replies so DMs go first
        from fmm import dm
        dm.run()
    except Exception as ex:
        print("dm skipped:", str(ex)[:150])
    try:  # Sunday "Top 5 of the week" / month-end "Best of" long video from our best Reels (from 20:00 BDT)
        from fmm import recap
        r = None  # owner 11 Dec: weekly recap dropped (4 views)
        if r:
            print("recap posted:", r)
    except Exception as ex:
        print("recap skipped:", str(ex)[:150])
    try:  # reply to the 2 best comments per recent post (Instagram + Facebook)
        from fmm import replies
        replies.run()
    except Exception as ex:
        print("replies skipped:", str(ex)[:150])
    try:  # 3 Dec: Facebook Reel views for MONITOR.gs (it has no Facebook token), saved with the state
        import requests
        r = requests.get(f"https://graph.facebook.com/v21.0/{poster.E['META_PAGE_ID']}/video_reels", timeout=30, params={
            "fields": "id,views,created_time", "limit": 25, "access_token": poster.E["META_PAGE_TOKEN"]}).json()
        reels = [{"id": v["id"], "views": v.get("views", 0), "at": v["created_time"][:19] + "Z"} for v in r["data"]]
        (slots.ROOT / "content" / "fb_views.json").write_text(json.dumps(
            {"at": dt.datetime.now(dt.UTC).strftime("%Y-%m-%dT%H:%M:%SZ"), "reels": reels}, indent=1), encoding="utf-8")
    except Exception as ex:
        print("fb views skipped:", str(ex).split("access_token")[0][:150])
    try:  # 4 Dec: today's views (BDT day) for the nightly MONITOR.gs email
        save_daily_views()
    except Exception as ex:
        print("daily views skipped:", str(ex).split("access_token")[0][:150])
    try:  # 2 Jan: follower counts + latest Instagram posts for the website
        save_social()
    except Exception as ex:
        print("social skipped:", str(ex).split("access_token")[0][:150])
    try:  # Tuesday night: weekly growth report + more of what works
        from fmm import growth
        growth.run()
    except Exception as ex:
        print("growth report skipped:", str(ex)[:150])
    try:  # new-player drops (Thursday 07:00 BDT, or any surprise batch) -> extra posts
        from fmm import newplayers
        if dt.datetime.now(BDT).hour >= 7:  # never at night (owner 3 Dec)
            newplayers.run()
    except Exception as ex:
        print("new-player check skipped:", str(ex)[:150])
    try:  # Thursday afternoon (after the drop): next 7 days' plan -> content/week_plan.md -> owner's Google Doc
        st = slots.load_state()
        if now.weekday() == 3 and now.hour >= 14 and st.get("plan_day") != now.date().isoformat():
            from fmm import weekplan
            weekplan.plan()
            st = slots.load_state()
            st["plan_day"] = now.date().isoformat()
            slots.STATE.write_text(json.dumps(st, indent=1, ensure_ascii=False), encoding="utf-8")
    except Exception as ex:
        print("week plan skipped:", str(ex)[:150])
    if not 7 <= dt.datetime.now(BDT).hour < 23:  # owner 3 Dec: no posts at weird times; the code goes out at 07:00
        print("night: codes wait until 07:00")
        sys.exit(0)  # 0: the run is fine
    codes.run()
    today = codes.QUEUE / dt.date.today().isoformat()
    if today.exists():
        poster.run_queue(today, "both")
    else:
        print("nothing new to post")
