"""Owner runs this: short user token + app secret -> never-expiring Page token, checked, saved in secrets/ (gitignored).
Changes nothing else: posting keeps the old token until the GitHub secret is replaced.   python tools/new_page_token.py"""
import subprocess, sys, time
from pathlib import Path
import requests

APP, PAGE, IG = "1160808463072609", "705738725948110", "17841473352545444"
OUT = Path(__file__).resolve().parent.parent / "secrets" / "publisher_page_token.txt"
NEED = {"pages_show_list", "pages_read_engagement", "pages_manage_posts", "instagram_basic", "instagram_content_publish"}


def get(path, **q):
    j = requests.get("https://graph.facebook.com/v21.0/" + path, params=q, timeout=60).json()
    if "error" in j:
        sys.exit("STOPPED: " + j["error"].get("message", "unknown error"))
    return j



def copied(what, ok):  # waits until the right thing is on the clipboard: nothing to paste or press
    print(f"WAITING: copy the {what} in Chrome now...", flush=True)
    for _ in range(600):
        c = subprocess.run(["powershell", "-NoProfile", "-Command", "Get-Clipboard"], capture_output=True, text=True).stdout.strip()
        if ok(c):
            print("   got it", flush=True)
            return c
        time.sleep(1)
    sys.exit("STOPPED: waited too long")


TXT = OUT.with_name("paste_here.txt")  # owner's choice: both values in this gitignored file, emptied after success
import re
t = TXT.read_text(encoding="utf-8-sig") if TXT.exists() else ""
sec, usr = re.search(r"(?<![0-9A-Za-z])[0-9a-f]{32}(?![0-9A-Za-z])", t), re.search(r"EAA\w{100,}", t)
secret = sec.group() if sec else copied("APP SECRET (press Show, then copy)", lambda c: len(c) == 32 and not set(c.lower()) - set("0123456789abcdef"))
user = usr.group() if usr else copied("USER TOKEN (from the Explorer)", lambda c: c.startswith("EAA") and len(c) > 100 and not any(x.isspace() for x in c))
long = get("oauth/access_token", grant_type="fb_exchange_token", client_id=APP, client_secret=secret, fb_exchange_token=user)
page = get(PAGE, fields="name,access_token", access_token=long["access_token"])
if not page.get("access_token"):
    sys.exit("STOPPED: no Page token. Was the FMM Page ticked when you logged in?")
tok = page["access_token"]
d = get("debug_token", input_token=tok, access_token=f"{APP}|{secret}")["data"]
missing = NEED - set(d["scopes"])
if d["app_id"] != APP or d["expires_at"] or missing:
    sys.exit(f"STOPPED: app {d['app_id']}, expires {d['expires_at']}, missing: {sorted(missing)}")
ig = get(IG, fields="username", access_token=tok)
OUT.write_text(tok, encoding="ascii")
TXT.write_text("")
subprocess.run(["powershell", "-NoProfile", "-Command", "Set-Clipboard -Value ' '"])  # forget the copied token
print(f"OK: {page['name']} + @{ig['username']}, never expires. Saved. Tell Claude: token done")
