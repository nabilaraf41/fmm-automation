"""The cloud's and the PC's side of the owner's private Telegram bot (BOT.gs, 2 Jan 2027).

    python -m fmm.botlink                  -> bot state + jobs the owner saved from his phone (read at every Start)
    python -m fmm.botlink done 3,4 "text"  -> takes jobs off the list and tells him "✅ Done" in Telegram
    python -m fmm.botlink connect <url>    -> one time: connects Telegram to the Google web app
The web app address is never in this public repo: Telegram itself keeps it (getWebhookInfo).
"""
import hashlib, json, sys, time
from pathlib import Path

import requests

from fmm import telegram


def key():
    return hashlib.sha256(("fmm-bot:" + telegram.token()).encode()).hexdigest()[:40]


def get(**params):
    url = telegram.call("getWebhookInfo")["url"]
    if not url:
        return {}
    try:
        return requests.get(url, params=params, timeout=40).json()  # url already holds ?k=
    except (requests.RequestException, ValueError) as ex:  # the text holds the key: never pass it on
        raise RuntimeError(f"bot: {type(ex).__name__}") from None


def control():
    """{paused, skip, codes}; {} when the bot cannot be read: then everything posts as planned."""
    if not telegram.token():
        return {}
    for i in range(3):
        try:
            return get()
        except RuntimeError as ex:
            print("bot not read:", str(ex)[:80])
            time.sleep(3 * i)
    return {}


def stopped(slot_key):
    """"skip" / "pause" / None for a planned post like 2027-01-03-0700."""
    c = control()
    return "pause" if c.get("paused") else "skip" if slot_key in c.get("skip", []) else None


def fetch(note):
    """The photo / voice / file of a job -> output/bot/ (gitignored)."""
    path = telegram.call("getFile", {"file_id": note["file"]})["file_path"]
    out = Path(__file__).resolve().parent.parent / "output" / "bot" / f"job{note['id']}{Path(path).suffix}"
    out.parent.mkdir(parents=True, exist_ok=True)
    try:
        r = requests.get(f"https://api.telegram.org/file/bot{telegram.token()}/{path}", timeout=90)
        r.raise_for_status()
    except requests.RequestException as ex:  # its text holds the key
        raise RuntimeError(type(ex).__name__) from None
    out.write_bytes(r.content)
    return out


def preview(media, caption, slot_key):
    """The finished post goes to the owner's phone, silently, with a Skip button. Never stops the post itself."""
    try:
        owner = control().get("owner")
        if not owner:
            return
        media = Path(media)
        kind = "video" if media.suffix == ".mp4" else "photo"
        h = int(slot_key[11:13])
        telegram.call("send" + kind.capitalize(), {
            "chat_id": owner, "disable_notification": "true",
            "caption": f"👀 Goes out at {h % 12 or 12}:{slot_key[13:]} {'AM' if h < 12 else 'PM'}\n\n{caption}"[:1000],
            "reply_markup": json.dumps({"inline_keyboard": [[{"text": "⏭️ Skip this post", "callback_data": "skip:" + slot_key}]]})},
            {kind: (media.name, media.read_bytes())})
        print("preview sent")
    except Exception as ex:
        print("preview skipped:", str(ex)[:100])


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["connect"]:
        assert a[1].startswith("https://script.google.com/macros/s/") and a[1].endswith("/exec")
        telegram.call("setWebhook", {"url": f"{a[1]}?k={key()}", "allowed_updates": '["message","callback_query"]', "drop_pending_updates": "false"})
        print("connected")
    elif a[:1] == ["done"]:
        r = get(done=a[1])
        telegram.call("sendMessage", {"chat_id": r["owner"], "text": "✅ Done: " + a[2]})
        print("told the owner")
    else:
        r = get(notes=1)
        print("paused" if r.get("paused") else "running", "| skip:", r.get("skip"), "| codes:", [c["code"] for c in r.get("codes", [])], "| owner locked:", bool(r.get("owner")))
        for n in r.get("notes", []):
            print(f"{n['id']}. [{n['at']}] {n['text']}")
            if n.get("file"):
                try:
                    print("   file:", fetch(n))
                except RuntimeError as ex:
                    print("   file not loaded:", str(ex)[:80])
