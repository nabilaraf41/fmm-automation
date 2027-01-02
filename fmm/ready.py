"""Finished videos made on the PC and posted by the cloud on a fixed date (pack / draft videos, owner 28 Dec).
Files live on the GitHub release "ready-videos" (not in git: 30-90 MB each). Reel = takes that dated slot (slots.build);
long = YouTube + Facebook from its hour on (run_cloud). A missing file never leaves a slot empty: the normal post runs."""
import datetime as dt
import json
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
URL = "https://github.com/nabilaraf41/fmm-automation/releases/download/ready-videos/"
TAGS = "#FCMobile #FCMobile27 #FIFAMobile #PackOpening #FMM"
REELS = {"2026-12-29-2200": ("draft_d_short", "pack", f"""110 DRAFTS and still NO HYYPIÄ 😭

2x Baines 123, 4x De Gea 122... and the one card I wanted never came 💔
What was your best pull from Winter Wonders? 👇

{TAGS}"""),
         "2026-12-30-2200": ("draft_c_short", "pack", f"""130 DRAFTS and THIS came in the LAST pack 😱

100 drafts for Shearer, then 30 more. James Rodríguez twice... and one last pack 👀
How many drafts did your best pull take? 👇

{TAGS}"""),
         "2026-12-31-1300": ("draft_e_short", "pack", f"""230 DRAFTS for ČECH 124... and he said NO 😭

Rémy 122 came FOUR times, De Jong 123 once. New Winter Wonders Draft E, Čech 124 never showed up 💔
Čech, De Jong or Rémy: who do you want most? 👇

{TAGS}"""),
         "2026-12-31-2200": ("draft_f_short", "pack", f"""190 DRAFTS and THEO 124 came in the LAST pack 😱

Hauge 122, Kolo Touré 123, then Theo Hernández 124 in the very last 10 drafts. New Winter Wonders Draft F 🔥
Theo, Kolo Touré or Hauge: who starts in your team? 👇

{TAGS}"""),
         "2027-01-01-2200": ("draft_a_short", "pack", f"""Vitinha, Debast or Wood: who would you take? 🤔

39 Winter Sale drafts, pick 1 of 3 every time. The last one gave me three 122s 👀
Tell me your pick and why 👇

{TAGS}"""),
         "2027-01-02-2200": ("draft_s_short", "pack", f"""I almost gave up after 60 drafts... then THIS 😱

70 Stellar Capricorn drafts for Vidić 124, and one pack changed everything 👀
Is Capricorn worth your drafts? 👇

📦 Pack: Stellar Capricorn Draft
⭐ Players: Vidić 124 CB (the goal)

{TAGS} #Vidic"""),
         "2027-01-04-2200": ("draft_b_short", "pack", f"""140 DRAFTS for PELÉ 124... then the game said STOP 😭

Shevchenko 123 and Lampard 123 came, but no Pelé, no Kempes, no Kahn, no Iniesta. Winter Sale Special Draft B, limit reached 💔
Shevchenko or Lampard: who are you keeping? 👇

📦 Pack: Winter Sale Special Draft B
⭐ Players: Pelé 124, Shevchenko 123, Lampard 123, Iniesta 124, Kahn 124, Kempes 124

{TAGS} #Pele #Shevchenko"""),
         "2027-01-06-2200": ("box_hamsik_short", "pack", f"""24,050 FC POINTS for HAMŠÍK 124 😳

First reward free, the last one 7,400. I claimed every single reward in Winter Wonders Box C until only Hamšík was left 👀
Would you go all the way or stop early? 👇

📦 Pack: Winter Wonders Box C
⭐ Players: Hamšík 124 CM, Toney 120 ST

{TAGS} #Hamsik #WinterWonders"""),
         "2027-01-09-2200": ("box_ronaldinho_short", "pack", f"""32,000 FC POINTS... and I already OWN all 5 legends 😭

Ballon d'Or board: Zidane, van Basten, Rivaldo, Ronaldinho or Kaká 124, pick 1. So I took Ronaldinho AGAIN 👀
Which one would you pick? 👇

📦 Pack: Ballon d'Or 124 pick
⭐ Players: Ronaldinho 124 LW, Zidane 124 CM, van Basten 124 ST, Rivaldo 124 LW, Kaká 124 CAM

{TAGS} #Ronaldinho #BallonDor"""),
         "2027-01-12-2200": ("box_varane_short", "pack", f"""This is the real price of VARANE 124 😳

12 rewards in Winter Wonders Box B, every one costs more than the last: 24,050 FC Points to clear it all 👀
Is Varane worth it at CB? 👇

📦 Pack: Winter Wonders Box B
⭐ Players: Varane 124 CB, Diogo Dalot 120 RB

{TAGS} #Varane #WinterWonders""")}
LONGS = {"2026-12-29-2000": ("draft_d_long", f"""I Opened 110 Winter Wonders Drafts for 124 HYYPIÄ 😱 | FC Mobile 27

110 drafts from Winter Wonders Draft D in FC Mobile 27, all in one go. 2x Baines 123, 4x De Gea 122... and Hyypiä?
Would you spend your drafts here or wait for TOTY? Tell me below 👇

0:00 I need Hyypiä
0:21 Baines 123
0:41 First De Gea 122
1:16 Two big ones in one pack
1:35 The last 10 drafts

{TAGS}""", ["fc mobile pack opening", "winter wonders fc mobile", "hyypia fc mobile", "baines 123", "de gea 122",
            "100 drafts fc mobile", "buka pack fc mobile", "abrindo packs fc mobile", "abriendo sobres fc mobile"]),
         "2026-12-30-2000": ("draft_c_long", f"""130 Drafts for SHEARER 123... The LAST Pack 😱 | FC Mobile 27

130 drafts from Winter Wonders Draft C in FC Mobile 27, all in one go. James Rodríguez 122 twice, and one last pack nobody expected.
Would you open 30 more after 100 drafts? Tell me below 👇

0:00 I have 100 drafts
0:28 30 drafts, nothing
0:57 James Rodríguez 122
1:36 James again?
1:51 The last 10 drafts

{TAGS}""", ["fc mobile pack opening", "winter wonders fc mobile", "shearer fc mobile", "james rodriguez fc mobile", "shearer 123",
            "100 drafts fc mobile", "buka pack fc mobile", "abrindo packs fc mobile", "abriendo sobres fc mobile"]),
         "2027-01-01-2000": ("draft_f_long", f"""190 Drafts for THEO HERNÁNDEZ 124... The LAST Pack 😱 | FC Mobile 27

I opened 190 packs of the new Winter Wonders Draft F with one goal: Theo Hernández 124. Hauge 122 and Kolo Touré 123 came first, then the last 10 drafts...
Would you open this draft? Tell me below 👇

0:00 The goal: Theo 124
0:47 Hauge 122 walkout
1:21 Kolo Touré 123 walkout
2:08 The last 10 drafts

{TAGS}""", ["fc mobile pack opening", "theo hernandez 124", "theo hernandez fc mobile", "kolo toure 123", "hauge 122", "winter wonders draft f", "winter wonders fc mobile",
            "fc mobile 27", "buka pack fc mobile", "abrindo packs fc mobile", "abriendo sobres fc mobile"]),
         "2027-01-02-2000": ("draft_e_long", f"""230 Drafts for ČECH 124... Did He Come? 😱 | FC Mobile 27

I opened 230 packs of the new Winter Wonders Draft E for one card: Petr Čech 124. De Jong 123 walked out, and Rémy 122 would not leave me alone 😅
Čech, De Jong or Rémy: who do you want most? 👇

0:00 The goal: Čech 124
0:25 First big pull: Rémy 122
1:16 100 drafts: again?!
1:33 De Jong 123 walkout
2:28 180 drafts
2:55 The last 10 drafts

📦 Pack: Winter Wonders Draft E
⭐ Players: Čech 124, De Jong 123, Rémy 122

{TAGS} #Cech #WinterWonders""", ["fc mobile pack opening", "petr cech 124", "cech fc mobile", "de jong 123", "remy 122", "winter wonders draft e", "winter wonders fc mobile",
            "fc mobile 27", "buka pack fc mobile", "abrindo packs fc mobile", "abriendo sobres fc mobile"]),
         "2027-01-03-2000": ("pack_349_long", f"""I Opened 349 Drafts in FC Mobile 27... Was It WORTH IT? 😱

Four drafts, 349 packs, one goal each: Hyypiä 124, Vidić 124, the Winter Sale picks and Shearer 123.
Which draft gave the best cards? Tell me below 👇

0:00 349 drafts
0:05 110 drafts for Hyypiä 124
1:45 70 Capricorn drafts for Vidić 124
2:56 39 Winter Sale drafts, pick 1 of 3
5:18 130 drafts for Shearer 123

📦 Pack: Winter Wonders Draft D + Draft C, Stellar Capricorn, Winter Sale
⭐ Players: Hyypiä 124, Vidić 124, Shearer 123

{TAGS} #WinterWonders #WinterSale""", ["fc mobile pack opening", "349 drafts fc mobile", "winter wonders fc mobile", "stellar capricorn fc mobile", "hyypia fc mobile",
            "vidic 124", "shearer 123", "fc mobile 27", "buka pack fc mobile", "abrindo packs fc mobile", "abriendo sobres fc mobile"]),
         "2027-01-05-2000": ("draft_b_long", f"""140 Drafts for PELÉ 124... I Hit The LIMIT 😱 | FC Mobile 27

I opened every pack the Winter Sale Special Draft B allows: 140. The goal was Pelé 124, with Iniesta, Kahn and Kempes 124 in there too. Shevchenko 123 and Lampard 123 walked out...
Was it worth it? Tell me below 👇

0:00 The goal: Pelé 124
0:31 Shevchenko 123
1:20 Lampard 123 walkout
1:48 The last 10 drafts

📦 Pack: Winter Sale Special Draft B
⭐ Players: Pelé 124, Iniesta 124, Kahn 124, Kempes 124, Shevchenko 123, Lampard 123

{TAGS} #Pele #WinterSale""", ["fc mobile pack opening", "pele 124", "pele fc mobile", "shevchenko 123", "lampard 123", "iniesta 124", "kahn 124", "winter sale special fc mobile",
            "fc mobile 27", "buka pack fc mobile", "abrindo packs fc mobile", "abriendo sobres fc mobile"]),
         "2027-01-08-2000": ("box_80100_long", f"""I Spent 80,100 FC Points on 3 Legends 😱 | FC Mobile 27

Three reward boards, every claim costs more than the last one. I claimed EVERYTHING to get Varane 124, Hamšík 124 and a Ballon d'Or legend... and then the game said OWNED 😭
Which one was worth it? Tell me below 👇

0:00 Varane 124: 24,050 FC Points
1:49 Hamšík 124: 24,050 FC Points
3:16 Ballon d'Or, pick 1 from 5: 32,000 FC Points

📦 Pack: Winter Wonders Box B + Box C, Ballon d'Or 124 pick
⭐ Players: Varane 124 CB, Hamšík 124 CM, Ronaldinho 124 LW, Zidane, van Basten, Rivaldo, Kaká

{TAGS} #Varane #BallonDor""", ["fc mobile pack opening", "hamsik 124", "varane 124", "ronaldinho 124", "ballon d'or fc mobile", "winter wonders fc mobile", "fc points fc mobile",
            "fc mobile 27", "buka pack fc mobile", "abrindo packs fc mobile", "abriendo sobres fc mobile"])}


def fetch(name, folder, to):
    """<name>.mp4 + <name>_cover.jpg from the release -> folder/<to>.mp4 + folder/<to>_cover.jpg"""
    import requests
    folder.mkdir(parents=True, exist_ok=True)
    for a, b in ((f"{name}.mp4", f"{to}.mp4"), (f"{name}_cover.jpg", f"{to}_cover.jpg")):
        r = requests.get(URL + a, timeout=300)
        r.raise_for_status()
        if len(r.content) != int(r.headers.get("Content-Length", len(r.content))) or len(r.content) < 10_000:
            raise RuntimeError(f"{a}: broken download")
        (folder / b).write_bytes(r.content)
    return folder / f"{to}.mp4"


EARLY = dt.timedelta(minutes=57)  # 31 Dec: the 8 PM long went out at 8:41; the run before it (one starts every ~55 min) now waits for 8:00


def long_due(now, log):
    """(name, caption, tags) of a long video whose time came in the last 24 h and that isn't in the log yet."""
    for key, (name, cap, tags) in LONGS.items():
        t = dt.datetime.strptime(key, "%Y-%m-%d-%H%M")
        if t - EARLY <= now.replace(tzinfo=None) < t + dt.timedelta(hours=24) and not any(Path(e.get("file", "")).stem == name for e in log):
            return name, cap, tags
    return None


def post_long(now):
    from fmm import poster, youtube
    due = long_due(now, json.loads(poster.LOG.read_text(encoding="utf-8")))
    if not due:
        return None
    name, cap, tags = due
    f = fetch(name, ROOT / "output" / "ready", name)
    t = next(dt.datetime.strptime(k, "%Y-%m-%d-%H%M") for k, v in LONGS.items() if v[0] == name)
    time.sleep(max(0, (t - dt.datetime.now(now.tzinfo).replace(tzinfo=None)).total_seconds()))
    from fmm import botlink
    if botlink.stopped(f"{t:%Y-%m-%d-%H%M}"):  # owner tapped Skip or Pause while it waited
        return None
    vid = youtube.upload(f, cap, short=False, tags=tags)[0]
    fb = None
    try:
        fb = poster.fb_video(f, cap)
        poster.fb_thumbnail(fb, f.with_name(name + "_cover.jpg"))
    except Exception as ex:
        print("facebook long video skipped:", str(ex)[:150])
    poster.log({"kind": "long", "file": str(f), "type": "long", "caption": cap[:300], "youtube": vid, "facebook": fb})
    try:
        youtube.add_to_playlist(vid, "pack")
    except Exception as ex:
        print("playlist skipped:", str(ex)[:100])
    return vid


if __name__ == "__main__":
    at = lambda h, d=29: dt.datetime(2026, 12, d, h, 5)
    assert long_due(at(20), []) and long_due(at(19), []) and not long_due(at(18), []) and long_due(at(1, 30), []) and long_due(at(21, 30), [])[0] == "draft_c_long"
    assert not long_due(at(21), [{"file": "/x/output/ready/draft_d_long.mp4"}])
    print("ready: ok")
