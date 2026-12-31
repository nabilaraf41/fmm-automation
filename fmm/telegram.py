"""Fan channel t.me/fcmobilemania: codes, new cards and Top 10s go there right after they post (owner 31 Dec).

Called by poster.post() and poster.post_carousel(); a failure here never touches the main post. Bot @fcmobilemania_bot, key TELEGRAM_BOT_TOKEN
(.env on the PC, GitHub Secret in the cloud). Only the fan channel: the bot is not in "Araf's Drive".

    python -m fmm.telegram          -> checks the key and the bot's admin rights, posts nothing
    python -m fmm.telegram codes    -> sends the working codes now (cloud only: workflow "FMM Telegram codes")
"""
import json, os, sys
from pathlib import Path

import requests

CHANNEL = "@fcmobilemania"
LINK = "https://t.me/fcmobilemania"
CODES_PAGE = "https://nabilaraf41.github.io/fmm-codes/"
TOP10 = {"statrank", "rank10", "podium", "shardguide"}


def token():
    if os.environ.get("TELEGRAM_BOT_TOKEN"):
        return os.environ["TELEGRAM_BOT_TOKEN"]
    from fmm import poster  # PC: .env
    return poster.E.get("TELEGRAM_BOT_TOKEN")


def wanted(kind, name, ctype):
    """Photos and swipe posts only (each one's Reel copy would be the same news twice), plus the new-cards Reel."""
    if kind in ("photo", "carousel") and (ctype in TOP10 or ctype == "newcard"):
        return True
    if kind == "photo" and name.startswith(("code_", "codes_", "b_drop")):
        return True
    return kind == "reel" and name.startswith("a_drop")


def text(caption, name):
    """No hashtags and no "Comment CODES" line: those only work on Instagram."""
    parts = [p.strip() for p in caption.split("\n\n")]
    parts = [p for p in parts if p and not p.startswith("#") and "I'll DM you" not in p]
    if name.startswith("code"):
        parts.append(f"🎁 All working codes: {CODES_PAGE}")
    return "\n\n".join(parts)[:1000]  # Telegram's caption limit is 1,024


def call(method, data=None, files=None):
    try:
        j = requests.post(f"https://api.telegram.org/bot{token()}/{method}", data=data, files=files, timeout=120).json()
    except requests.RequestException as ex:  # its text holds the URL with the key: never pass it on
        raise RuntimeError(f"{method}: {type(ex).__name__}") from None
    if not j.get("ok"):
        raise RuntimeError(f"{method}: {j.get('description')}")
    return j["result"]


def share(kind, files, caption, ctype=None):
    files = [Path(f) for f in files]
    name = files[0].name
    if not (token() and wanted(kind, name, ctype)):
        return None
    cap = text(caption, name)
    if len(files) > 1:
        media = [{"type": "photo", "media": f"attach://f{i}", **({"caption": cap} if i == 0 else {})} for i in range(len(files[:10]))]
        r = call("sendMediaGroup", {"chat_id": CHANNEL, "media": json.dumps(media)},
                 {f"f{i}": (f.name, f.read_bytes()) for i, f in enumerate(files[:10])})[0]
    else:
        what = "video" if kind == "reel" else "photo"
        r = call("send" + what.capitalize(), {"chat_id": CHANNEL, "caption": cap}, {what: (name, files[0].read_bytes())})
    print("telegram:", r["message_id"])
    return r["message_id"]


def send_codes():
    from fmm import codes
    seen = codes.load_state().get("rejected", {})
    live = [c for c in codes.parse_active(codes.fetch()) if c["code"] not in seen]
    if not live:
        return print("no working codes")
    lines = "\n".join(f"✅ {c['code']} ({c['reward']})" for c in live)
    msg = (f"🎁 WORKING FC MOBILE CODES RIGHT NOW\n\n{lines}\n\nRedeem at {codes.REDEEM_SITE}\n\n"
           f"New codes land here first 🔔\nAll codes: {CODES_PAGE}")
    print("telegram:", call("sendMessage", {"chat_id": CHANNEL, "text": msg, "link_preview_options": '{"is_disabled": true}'})["message_id"])


if __name__ == "__main__":
    if "codes" in sys.argv:
        if os.environ.get("GITHUB_ACTIONS") != "true":
            sys.exit("only the cloud posts (owner rule)")
        send_codes()
        sys.exit()
    assert wanted("photo", "code_ABC.png", None) and not wanted("reel", "code_ABC_reel.mp4", None)
    assert wanted("carousel", "slot_1.png", "statrank") and not wanted("reel", "slot.mp4", "statrank")
    assert wanted("reel", "a_drop_reel.mp4", None) and not wanted("reel", "slot.mp4", "stopgame")
    t = text("🎁 NEW CODE: X\n\nReward: gems\n\n📩 Comment CODES and I'll DM you every working FC Mobile code\n\n#FCMobile", "code_X.png")
    assert "#" not in t and "DM you" not in t and CODES_PAGE in t
    me = call("getMe")
    m = call("getChatMember", {"chat_id": CHANNEL, "user_id": me["id"]})
    print("bot", me["username"], "|", m["status"], "| can post:", m.get("can_post_messages"))
