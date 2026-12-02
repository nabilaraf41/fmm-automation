"""Owner runs this: .env + secrets/ -> one AES-256 password-locked zip for the phone.   python tools/secrets_backup.py"""
import getpass, sys
from pathlib import Path
import pyzipper

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "D:/downloads/FMM_SECRETS_LOCKED.zip")
files = [ROOT / ".env"] + [f for f in (ROOT / "secrets").iterdir() if f.is_file() and f.suffix != ".zip" and f.stat().st_size]
print("Nothing shows while you type. Choose 12+ characters you will remember.")
while True:
    a = getpass.getpass("Password: ")
    if len(a) < 12:
        print("Too short (12 or more).")
    elif a != getpass.getpass("Same password again: "):
        print("They are different. Try again.")
    else:
        break
with pyzipper.AESZipFile(OUT, "w", compression=pyzipper.ZIP_DEFLATED, encryption=pyzipper.WZ_AES) as z:
    z.setpassword(a.encode())
    for f in files:
        z.write(f, f.relative_to(ROOT).as_posix())
with pyzipper.AESZipFile(OUT) as z:
    z.setpassword(a.encode())
    assert z.testzip() is None and all(i.flag_bits & 1 for i in z.infolist()), "check failed"
print(f"OK: {len(files)} files locked in {OUT}")
