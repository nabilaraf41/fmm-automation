"""Weekly growth loop (Mondays): learn which post types work and post more of them.

Reads last week's posts from content/posted.json, fetches results (YouTube views, Instagram views/likes/comments,
Facebook likes/comments), scores each post type, writes content/weekly_report.md and sets
featured.json -> "boost" (best photo format, gets extra turns) and "drop" (worst, skipped) for the photo rotation.
"""
import time, collections, datetime as dt, json, statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPORT = ROOT / "content" / "weekly_report.md"


def score(m):
    """One number per post: views count once, likes/comments count 10x (they push reach)."""
    return m.get("views", 0) + 10 * (m.get("likes", 0) + m.get("comments", 0))


def rank(posts):
    """[(type, avg_score, n)] best first; types with fewer than 2 posts are ignored."""
    by = collections.defaultdict(list)
    for p in posts:
        by[p["type"]].append(p["score"])
    return sorted(((t, sum(v) / len(v), len(v)) for t, v in by.items() if len(v) >= 2), key=lambda x: -x[1])


def metrics(entry):
    from fmm import poster
    m = collections.Counter()
    if entry.get("youtube"):
        try:
            from fmm import youtube
            st = youtube.service().videos().list(part="statistics", id=entry["youtube"]).execute()["items"][0]["statistics"]
            m.update(views=int(st.get("viewCount", 0)), likes=int(st.get("likeCount", 0)),
                     comments=int(st.get("commentCount", 0)), yt_views=int(st.get("viewCount", 0)))
        except Exception:
            pass
    if entry.get("instagram"):
        try:
            j = poster.call("GET", entry["instagram"], params={"fields": "like_count,comments_count"})
            m.update(likes=j.get("like_count", 0), comments=j.get("comments_count", 0),
                     ig_eng=j.get("like_count", 0) + j.get("comments_count", 0))
        except Exception:
            pass
        try:  # needs instagram_manage_insights on the token; without it Instagram views stay 0
            ins = poster.call("GET", f"{entry['instagram']}/insights", params={"metric": "views"})
            v = sum(x["values"][0]["value"] for x in ins.get("data", []))
            m.update(views=v, ig_views=v)
        except Exception:
            pass
    if entry.get("facebook"):
        try:
            j = poster.call("GET", entry["facebook"], params={"fields": "likes.summary(true),comments.summary(true)"})
            m.update(likes=j.get("likes", {}).get("summary", {}).get("total_count", 0),
                     comments=j.get("comments", {}).get("summary", {}).get("total_count", 0))
            m.update(fb_eng=j.get("likes", {}).get("summary", {}).get("total_count", 0)
                     + j.get("comments", {}).get("summary", {}).get("total_count", 0))
            if entry.get("kind") == "reel":  # Reel ids are videos: Facebook shares their view count
                v = poster.call("GET", entry["facebook"], params={"fields": "views"}).get("views", 0)
                m.update(views=v, fb_views=v)
        except Exception:
            pass
    return m


def type_of(e):
    """Logged type, or guessed from the file name for posts made before types were logged."""
    if e.get("type"):
        return e["type"]
    n = Path(e.get("file", "").replace("\\", "/")).name.lower()
    return ("roundup" if n.startswith("codes_roundup") else "code_reel" if n.startswith("code_") and n.endswith(".mp4")
            else "code" if n.startswith("code_") else "pack" if n.startswith("pack") else None)


def flops(log, views, today):
    """Owner 23 Dec: formats whose last 3 posts (last 45 days, 2+ days old) ALL got under half the views of the posts
    around them (+-1 day, so a bad week for the whole channel drops nothing). After 45 days a format may try again."""
    day = lambda e: dt.date.fromisoformat(e["at"][:10])
    ok = [e for e in log if e.get("youtube") in views and e.get("type") and e.get("kind") != "long"
          and 2 <= (today - day(e)).days <= 45]
    near = lambda e: statistics.median(views[x["youtube"]] for x in ok if abs((day(x) - day(e)).days) <= 1)
    out = []
    for t in sorted({e["type"] for e in ok}):
        last = sorted((e for e in ok if e["type"] == t), key=lambda e: e["at"])[-3:]
        if len(last) == 3 and all(views[e["youtube"]] < near(e) / 2 for e in last):
            out.append(t)
    return out


def yt_views(ids):
    from fmm import youtube
    s, out = youtube.service(), {}
    for i in range(0, len(ids), 50):
        for v in s.videos().list(part="statistics", id=",".join(ids[i:i + 50])).execute()["items"]:
            out[v["id"]] = int(v["statistics"].get("viewCount", 0))
    return out


def run(force=False):
    from fmm import slots
    now = dt.datetime.now(dt.timezone(dt.timedelta(hours=6)))
    st = slots.load_state()
    week = now.strftime("%G-W%V")
    if not force and (now.weekday() != 1 or now.hour < 20 or st.get("growth_week") == week):  # owner: Tuesday night, once
        return
    log = json.loads((ROOT / "content" / "posted.json").read_text(encoding="utf-8"))
    since = (now - dt.timedelta(days=8)).strftime("%Y-%m-%d")
    posts = []
    for e in log:
        if e.get("at", "") < since or not type_of(e):
            continue
        m = metrics(e)
        time.sleep(2)  # 22 Nov: Meta blocks stats reads after ~100 fast calls (later posts then showed 0)
        posts.append({"type": type_of(e), "kind": e["kind"], "score": score(m), "at": e["at"][:10],
                      "hour": e["at"][11:13], "hook_style": e.get("hook_style"), "stop": e.get("stop"), **m})
    ranked = rank(posts)
    stops = [p for p in posts if p.get("stop")]  # owner 26 Nov: new 122-124 cards vs famous players in "stop on"
    if stops:
        stop_lines = ["", "## Stop game: new cards vs famous players", "",
                      "| Kind | Posts | Avg YouTube views | Avg IG views | Avg comments |", "|---|---|---|---|---|"]
        for k in ("new", "famous"):
            g = [p for p in stops if p["stop"] == k]
            if g:
                a = lambda f: sum(p.get(f, 0) for p in g) / len(g)
                stop_lines.append(f"| {k} | {len(g)} | {a('yt_views'):,.0f} | {a('ig_views'):,.0f} | {a('comments'):.1f} |")
    else:
        stop_lines = []
    rotation = {"review_post", "rank10", "versus", "compare4", "xi", "rate", "meme"}  # 22 Dec: dropped formats can never be boosted back
    photo = [r for r in ranked if r[0] in rotation]  # only formats the photo slots can actually schedule
    st["growth_week"] = week
    st["boost"] = photo[0][0] if photo else None
    st["drop"] = photo[-1][0] if len(photo) >= 4 else None  # only drop when there's enough to compare
    try:  # text, not a list: savestate unions lists, so a format could never leave it again
        since45 = (now - dt.timedelta(days=45)).strftime("%Y-%m-%d")
        st["flops"] = ",".join(flops(log, yt_views([e["youtube"] for e in log if e.get("youtube") and e.get("at", "") >= since45]), now.date()))
    except Exception as ex:
        print("flop check skipped:", str(ex)[:120])
    slots.STATE.write_text(json.dumps(st, indent=1, ensure_ascii=False), encoding="utf-8")
    lines = [f"# FMM weekly report — {week}", "", f"{len(posts)} posts checked.", "",
             "| Type | Avg score | Posts |", "|---|---|---|"]
    lines += [f"| {t} | {s:.0f} | {n} |" for t, s, n in ranked]
    lines += stop_lines
    tot = lambda k: sum(p.get(k, 0) for p in posts)
    lines += ["", "## By platform", "", "| Platform | Views | Likes + comments |", "|---|---|---|",
              f"| YouTube | {tot('yt_views'):,} | — |", f"| Instagram | (needs insights permission) | {tot('ig_eng'):,} |",
              f"| Facebook (Reels) | {tot('fb_views'):,} | {tot('fb_eng'):,} |"]
    by_hour = collections.defaultdict(list)
    for p in posts:
        by_hour[p["hour"]].append(p["score"])
    lines += ["", "## By posting hour (BDT)", "", "| Hour | Avg score | Posts |", "|---|---|---|"]
    lines += [f"| {h}:00 | {sum(v) / len(v):.0f} | {len(v)} |" for h, v in sorted(by_hour.items())]
    # hook test: compare first-line styles on Instagram views (main posts and trials both reach Instagram)
    from fmm.review import HOOKS
    by_hook = collections.defaultdict(list)
    for p in posts:
        if p.get("hook_style") is not None and p.get("ig_views"):
            by_hook[p["hook_style"]].append(p["ig_views"])
    if by_hook:
        avg = {h: sum(v) / len(v) for h, v in by_hook.items()}
        st["hook_best"] = max(avg, key=avg.get)  # next week's main posts use the winning style
        slots.STATE.write_text(json.dumps(st, indent=1, ensure_ascii=False), encoding="utf-8")
        lines += ["", "## Hook test (Instagram views)", "", "| Hook style | Avg views | Posts |", "|---|---|---|"]
        lines += [f"| {HOOKS[h]} | {avg[h]:.0f} | {len(by_hook[h])} |" for h in sorted(avg, key=lambda h: -avg[h])]
    longs = [e for e in log if e.get("kind") == "long" and e.get("youtube")]
    if longs:  # YPP needs 4,000 watch hours (8,000 from 1 Feb 2027); watch time itself needs the yt-analytics scope
        lv = [(e["at"][:10], e["youtube"], metrics(e).get("yt_views", 0)) for e in longs]
        lines += ["", "## Long videos (all time, YouTube views)", "", "| Posted | Video | Views |", "|---|---|---|"]
        lines += [f"| {a} | https://youtu.be/{v} | {n:,} |" for a, v, n in lv]
        lines += ["", f"Total long-video views: {sum(n for *_, n in lv):,} (watch hours: YouTube Studio → Analytics)"]
    lines += ["", "## Top 5 posts", ""] + [f"{i}. {p['at']} {p['type']} ({p['kind']}): score {p['score']:,}"
                                           for i, p in enumerate(sorted(posts, key=lambda p: -p["score"])[:5], 1)]
    lines += ["", f"More of: **{st['boost'] or '—'}** · less of: **{st['drop'] or '—'}** · dropped after 3 flops: **{st.get('flops') or '—'}**",
              "", "Score = views + 10 × (likes + comments), summed over Facebook, Instagram and YouTube."]
    lines += weekly_check(log)  # owner 30 Nov: the full CHK/STATS/IG/RADAR cycle every Tuesday night
    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


def weekly_check(log):
    """Followers, IG collab accept %, and RADAR (last week's FC Mobile outlier Shorts) as report sections."""
    import re, statistics, requests
    from fmm import poster, youtube, collabs
    out = []
    try:
        e, g = poster.env(), "https://graph.facebook.com/v21.0/"
        f = lambda i: requests.get(g + i, params={"fields": "followers_count", "access_token": poster.TOKEN}, timeout=30).json().get("followers_count")
        yt = youtube.service().channels().list(mine=True, part="statistics").execute()["items"][0]["statistics"]
        out += ["", "## Followers", "", f"IG {f(e['IG_USER_ID'])} · FB {f(e['META_PAGE_ID'])} · "
                f"YT {yt['subscriberCount']} subs, {int(yt['viewCount']):,} views"]
    except Exception as ex:
        out += ["", f"Followers skipped: {str(ex)[:100]}"]
    try:
        st = collabs.refresh(poster.TOKEN, log)
        nv = json.loads((ROOT / "content" / "collaborators.json").read_text(encoding="utf-8")).get("not_visible", [])
        out += ["", "## IG collab partners", "", "| Partner | Accepted | Pending | Accept % | Status |", "|---|---|---|---|---|"]
        for n, x in sorted(st.get("_status", {}).items(), key=lambda kv: -kv[1].get("Accepted", 0)):
            a, p = x.get("Accepted", 0), x.get("Pending", 0)
            flag = "not visible" if n in nv else "held" if collabs.held(st, n) else "message him" if a + p >= 10 and a / (a + p) < .35 else "ok"
            out.append(f"| {n} | {a} | {p} | {100 * a / max(1, a + p):.0f}% | {flag} |")
    except Exception as ex:
        out += ["", f"Collabs skipped: {str(ex)[:100]}"]
    try:
        yt = youtube.service()
        after = (dt.datetime.now(dt.UTC) - dt.timedelta(days=7)).strftime("%Y-%m-%dT%H:%M:%SZ")
        ids = {i["id"]["videoId"] for q in ("fc mobile", "fc mobile shorts", "ea fc mobile") for i in yt.search().list(
            q=q, part="id", type="video", videoDuration="short", order="viewCount", publishedAfter=after, maxResults=25).execute()["items"]}
        med, rows = {}, []
        for v in yt.videos().list(id=",".join(list(ids)[:50]), part="snippet,statistics,contentDetails").execute()["items"]:
            c = v["snippet"]["channelId"]
            if c not in med:
                vid = [i["contentDetails"]["videoId"] for i in yt.playlistItems().list(playlistId="UU" + c[2:], part="contentDetails", maxResults=30).execute()["items"]]
                med[c] = statistics.median(int(x["statistics"].get("viewCount", 0)) for x in yt.videos().list(id=",".join(vid), part="statistics").execute()["items"]) or 1
            n = int(v["statistics"].get("viewCount", 0))
            m = re.match(r"PT(?:(\d+)M)?(?:(\d+)S)?", v["contentDetails"]["duration"])
            rows.append((n / med[c], n, int(m.group(1) or 0) * 60 + int(m.group(2) or 0), v["snippet"]["channelTitle"], v["snippet"]["title"][:70]))
        out += ["", "## RADAR: FC Mobile outlier Shorts (last 7 days)", "", "| x usual | Views | Length | Creator | Hook |", "|---|---|---|---|---|"]
        out += [f"| {x:.0f}x | {n:,} | {s}s | {c} | {t.replace('|', '/')} |" for x, n, s, c, t in sorted(rows, reverse=True)[:10]]
    except Exception as ex:
        out += ["", f"RADAR skipped: {str(ex)[:100]}"]
    return out


def to_docx(folder=r"D:\FMM INFOS\DOCS"):
    """PC only: this week's report as a Word file in the owner's folder, opened on screen once."""
    import os, docx
    text = REPORT.read_text(encoding="utf-8").splitlines()
    out = Path(folder) / f"FMM weekly report {text[0].split('—')[-1].strip()}.docx"
    if out.exists():
        return
    d = docx.Document()
    rows = []
    for line in text + [""]:
        if line.startswith("|"):  # markdown table -> Word table
            if not set(line) <= set("|-"):
                rows.append([c.strip() for c in line.strip("|").split("|")])
            continue
        if rows:
            t = d.add_table(rows=0, cols=len(rows[0]), style="Light Grid Accent 1")
            for r in rows:
                for c, v in zip(t.add_row().cells, r):
                    c.text = v
            rows = []
        if line.startswith("#"):
            d.add_heading(line.lstrip("# "), level=1 if line.startswith("# ") else 2)
        elif line:
            d.add_paragraph(line.replace("**", ""))
    out.parent.mkdir(parents=True, exist_ok=True)
    d.save(out)
    os.startfile(out)
    print("report saved:", out)


if __name__ == "__main__":
    import sys
    if "--pc" in sys.argv:  # Tuesday-night PC task: make the report if the cloud hasn't yet, then the Word file
        run()
        week = dt.datetime.now(dt.timezone(dt.timedelta(hours=6))).strftime("%G-W%V")
        if REPORT.exists() and week in REPORT.read_text(encoding="utf-8").splitlines()[0]:  # only this week's report
            to_docx()
        sys.exit()
    assert rank([{"type": "a", "score": 10}, {"type": "a", "score": 30}, {"type": "b", "score": 5},
                 {"type": "b", "score": 7}, {"type": "c", "score": 999}]) == [("a", 20.0, 2), ("b", 6.0, 2)]
    assert type_of({"file": "output/queue/x/code_ABC_reel.mp4"}) == "code_reel"
    assert score({"views": 100, "likes": 3, "comments": 2}) == 150
    run(force="--now" in sys.argv)
