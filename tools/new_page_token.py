"""Owner runs this: short user token + app secret -> never-expiring Page token, checked, saved in secrets/ (gitignored).
Changes nothing else: posting keeps the old token until the GitHub secret is replaced.   python tools/new_page_token.py"""
import subprocess, sys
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



def copied(what):  # reads the clipboard, so nothing is pasted or shown
    input(f"Copy the {what} in Chrome, come back here, press Enter (do not paste)... ")
    return subprocess.run(["powershell", "-NoProfile", "-Command", "Get-Clipboard"], capture_output=True, text=True).stdout.strip()


secret = copied("APP SECRET")
if len(secret) != 32 or set(secret.lower()) - set("0123456789abcdef"):
    sys.exit(f"STOPPED: got {len(secret)} characters, an app secret is 32 (0-9, a-f). Copy it again.")
user = copied("USER TOKEN")
if not user.startswith("EAA"):
    sys.exit(f"STOPPED: got {len(user)} characters, a user token starts with EAA. Copy it again.")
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
subprocess.run(["powershell", "-NoProfile", "-Command", "Set-Clipboard -Value ' '"])  # forget the copied token
print(f"OK: {page['name']} + @{ig['username']}, never expires. Saved. Tell Claude: token done")
