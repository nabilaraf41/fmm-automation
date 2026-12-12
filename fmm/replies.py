"""Reply to the 2 best comments on each recent post (Instagram + Facebook). Never more than 2 per post.

Best = most likes, then the most substantive text. Skips our own comments, emoji-only / 1-word comments and
anything already replied to. Replies are short, in FMM's voice, varied, and go through the humanizer.
Runs in the 2-hourly job: python -m fmm.replies
"""
import json, random, re, time
from pathlib import Path

from fmm import poster
from fmm.captions import polish

ROOT = Path(__file__).resolve().parent.parent
STATE = ROOT / "content" / "replies.json"
PER_POST = 2
IG_REPLIES = True  # token has instagram_manage_comments (checked 10 Nov 2026)
DAYS = 3

# owner 9 Dec: shorter replies that always end with a question, so people reply again
QUESTION = ["{short} Got it?", "{short} Which card you going for?", "{short} Worked for you?"]
THANKS = ["Thanks bro 🔥 Who's your best card?", "Appreciate it 🙌 What should we cover next?",
          "Thank you! Who do you want in the next one?", "Glad you liked it 🔥 Rate it 1-10?"]
OPINION = ["Fair take! Who would you pick instead?", "Interesting 👀 What's your OVR?",
           "Respect! Who's your striker right now?", "Could be! Better than your main card?"]
# owner 12 Dec: people who won the stop game on YouTube always get a reply that makes them want the next round
HOOKS = ["Okay you're actually good 😳 Tomorrow's player is faster. Subscribe so you don't miss your rematch",
         "That was too easy for you 😤 I'm coming back with a harder one. Subscribe and prove it wasn't luck",
         "1-0 to you 👏 Next round is tomorrow. Subscribe, I want my revenge",
         "Those reflexes are serious 🔥 Subscribe and let's see how long your streak lasts",
         "Lucky or skilled? 👀 Only the next one will tell. Subscribe and come back tomorrow",
         "You beat me today 😭 Subscribe, you're not escaping the next one",
         "Respect 🫡 Now do it 3 days in a row. Subscribe and start your streak",
         "Goalkeeper reactions 🧤 A new one drops every day. Subscribe and keep your record alive",
         "Nice one 👑 Which player should I try to beat you with next? Subscribe so you see if I pick him",
         "You made that look easy 😮\u200d💨 Day 1 done. Subscribe for Day 2",
         # 12 Dec: 40 more (dare, challenge, revenge, pride)
         "I dare you to beat me 2 days in a row 😈 Subscribe, round 2 is tomorrow",
         "Dare: stop the next one on your first try. Subscribe and show me",
         "I dare you to do it with one eye closed 😂 Subscribe, tomorrow we find out",
         "Dare accepted? Subscribe and stop tomorrow's player in 1 try 🎯",
         "I dare you to send the next one to your best friend and beat him 😏 Subscribe first",
         "Bet you can't stop the next one 👀 Subscribe and prove me wrong",
         "I dare you to try it on 2x speed 💀 Subscribe if you survive",
         "Double dare: no pausing, first try only. Subscribe, the next one is coming 🔥",
         "I dare you to come back tomorrow 😤 Subscribe, or I'll say you got scared",
         "Say \"easy\" again after the next one 😏 Subscribe, I dare you",
         "Challenge: 5 stops in a row. You're at 1. Subscribe and finish it 🔥",
         "Level 1 done ✅ Level 2 drops tomorrow. Subscribe to unlock it",
         "7-day challenge starts now. Subscribe and don't break the streak 📅",
         "You passed the easy one 😅 Subscribe, the boss level is coming",
         "Only 4 more wins and you're a legend 👑 Subscribe and keep counting",
         "New challenge for you: beat today's number of tries tomorrow. Subscribe 🎯",
         "You vs me, best of 3. You're 1-0 up. Subscribe for game 2 ⚔️",
         "Can you stay unbeaten this week? 👀 Subscribe and let's find out",
         "One win is luck, three is skill. Subscribe and show me which one you are",
         "Next challenge: zero misses. Subscribe and try it tomorrow 🧤",
         "This isn't over 😤 Subscribe, I want my rematch",
         "You won the battle, not the war ⚔️ Subscribe, I'm coming back tomorrow",
         "I'm taking this personally 😭 Subscribe and give me a rematch",
         "My revenge is already planned 😈 Subscribe so you see it coming",
         "Enjoy the win today 😏 Subscribe, tomorrow is my turn",
         "You just made me angry 😂 Subscribe, the next player is for you",
         "I let you win that one 🙄 Subscribe and see what happens next time",
         "Nobody beats me twice 😤 Subscribe and try",
         "Rematch tomorrow. Same place. Subscribe and don't be late ⏰",
         "I need to win one back 😭 Subscribe, don't run away now",
         "Don't leave as a one-time winner 👀 Subscribe and defend your title",
         "You're the champion until tomorrow 👑 Subscribe and defend the belt",
         "Winners come back, lucky ones disappear 😏 Subscribe, which one are you?",
         "Your streak dies if you miss tomorrow 💀 Subscribe and keep it alive",
         "Round 2 is where it gets serious 👀 Subscribe and see if you survive",
         "I'll remember this name 📝 Subscribe, I'm waiting for you tomorrow",
         "That was the warm-up 😮‍💨 Subscribe, the real one is coming",
         "Those hands deserve a harder test 🧤 Subscribe, I've got one for you",
         "Your win is saved ✅ Subscribe and make it 2",
         "Scared of the next one? 😏 Subscribe and prove you're not"]
WIN = re.compile(r"\b(i (did|got|stop+ed|can)|did it|got (it|him)|stop+ed|easy|ez+|(1st|2nd|3rd|first|second|third|one|\d+) (try|tries|attempt|time)s?)\b", re.I)
CODE_Q = "Redeem at redeem.fcm.ea.com ⏳"
PACK_Q = "No guarantee, just what we test 🙏"


def clean(t):
    return re.sub(r"\s+", " ", t or "").strip()


SPAM = re.compile(r"(join|tournament|dm me|check (my|our)|promo|giveaway|follow (me|back)|http|www\.|\.com|whatsapp|telegram|t\.me)", re.I)


def worth_replying(text):
    if SPAM.search(text):  # promo/bot comments never get a reply (it would boost them under our post)
        return False
    words = re.findall(r"[A-Za-zঀ-৿]{2,}", text)  # Latin or Bangla words
    return len(words) >= 2


def reply_for(text, rnd):
    t = text.lower()
    if "?" in t or re.search(r"\b(how|where|when|what|which|kivabe|kothay)\b", t):
        if "code" in t or "redeem" in t:
            short = CODE_Q
        elif "pack" in t or "trick" in t:
            short = PACK_Q
        else:
            short = "We cover it in our posts 👀"
        return rnd.choice(QUESTION).format(short=short)
    if re.search(r"\b(thanks|thank|nice|great|love|best|good|awesome|op|fire)\b", t):
        return rnd.choice(THANKS)
    return rnd.choice(OPINION)


def yt_reply(text, rnd, used):
    """YouTube: a win gets the next of the 10 hooks, anything else the normal reply."""
    if "?" in text or not WIN.search(text) or re.search(r"\b(not|never|can'?t|didn'?t|ai)\b", text, re.I):
        return reply_for(text, rnd)
    return HOOKS[sum(m in HOOKS for m in used) % len(HOOKS)]


def ig_targets(media_id, me):
    j = poster.call("GET", f"{media_id}/comments", params={"fields": "id,text,like_count,username,replies{username}", "limit": 50})
    out = []
    for c in j.get("data", []):
        if c.get("username") == me or any(r.get("username") == me for r in c.get("replies", {}).get("data", [])):
            continue
        out.append((c.get("like_count", 0), len(clean(c.get("text"))), c["id"], clean(c.get("text"))))
    return out


def fb_targets(obj_id):
    j = poster.call("GET", f"{obj_id}/comments", params={"fields": "id,message,like_count,from,comments{from}", "limit": 50})
    out = []
    for c in j.get("data", []):
        if (c.get("from") or {}).get("id") == poster.PAGE:
            continue
        if any((r.get("from") or {}).get("id") == poster.PAGE for r in c.get("comments", {}).get("data", [])):
            continue
        out.append((c.get("like_count", 0), len(clean(c.get("message"))), c["id"], clean(c.get("message"))))
    return out


def yt_targets(video_id):
    """Top-level YouTube comments of one video -> (likes, length, comment id, text). Needs the force-ssl login."""
    from fmm import youtube
    r = youtube.service().commentThreads().list(part="snippet,replies", videoId=video_id, maxResults=50,
                                                 textFormat="plainText").execute()
    out = []
    for t in r.get("items", []):
        c = t["snippet"]["topLevelComment"]
        sn = c["snippet"]
        me = t["snippet"]["channelId"]
        if any((x["snippet"].get("authorChannelId") or {}).get("value") == me
               for x in [c] + t.get("replies", {}).get("comments", [])):
            continue
        out.append((sn.get("likeCount", 0), len(clean(sn.get("textDisplay"))), c["id"], clean(sn.get("textDisplay"))))
    return out


def yt_send(cid, msg):
    from fmm import youtube
    youtube.service().comments().insert(part="snippet", body={"snippet": {"parentId": cid, "textOriginal": msg}}).execute()


def run():
    st = json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {"replied": {}, "per_post": {}}
    log = json.loads((ROOT / "content" / "posted.json").read_text(encoding="utf-8"))
    since = time.strftime("%Y-%m-%d", time.localtime(time.time() - DAYS * 86400))
    me = poster.call("GET", poster.IG, params={"fields": "username"})["username"]
    rnd = random.Random()
    sent = 0
    for e in log:
        if e.get("at", "") < since:
            continue
        for platform, obj, targets, send in (
            ("instagram", None if not IG_REPLIES else e.get("instagram"), lambda o: ig_targets(o, me),
             lambda cid, msg: poster.call("POST", f"{cid}/replies", data={"message": msg})),
            ("facebook", e.get("facebook"), fb_targets,
             lambda cid, msg: poster.call("POST", f"{cid}/comments", data={"message": msg})),
            ("youtube", e.get("youtube"), yt_targets, yt_send)):  # owner 16 Nov: engagement on Shorts too
            if not obj:
                continue
            key = f"{platform}:{obj}"
            left = PER_POST - st["per_post"].get(key, 0)
            if left <= 0:
                continue
            try:
                cands = [c for c in targets(obj) if c[2] not in st["replied"] and worth_replying(c[3])]
            except Exception as ex:
                print(f"{platform} comments skipped:", str(ex)[:120]); continue
            for likes, _, cid, text in sorted(cands, reverse=True)[:left]:
                raw = yt_reply(text, rnd, st["replied"].values()) if platform == "youtube" else reply_for(text, rnd)
                msg = raw if raw in HOOKS else polish(raw).split("\n")[0]
                try:
                    send(cid, msg)
                except Exception as ex:
                    print(f"{platform} reply failed:", str(ex)[:120]); continue
                st["replied"][cid] = msg
                st["per_post"][key] = st["per_post"].get(key, 0) + 1
                sent += 1
                print(f"replied on {platform}: '{text[:50]}' -> '{msg}'")
                time.sleep(rnd.uniform(4, 10))  # human-like spacing, never a burst
    STATE.write_text(json.dumps(st, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"replies sent: {sent}")


if __name__ == "__main__":
    r = random.Random(1)
    assert "redeem" in reply_for("where do i use the code?", r).lower()
    assert not worth_replying("🔥🔥") and worth_replying("nice card bro")
    assert yt_reply("I did it first try", r, []) == HOOKS[0] and yt_reply("got him", r, HOOKS[:3]) == HOOKS[3]
    assert yt_reply("Useless content", r, []) not in HOOKS and yt_reply("i didn't get it", r, []) not in HOOKS
    run()
