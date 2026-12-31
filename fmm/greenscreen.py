"""Green-screen meme Reels (owner 9 Dec): an FC Mobile card behind a viral green-screen template.

Templates: assets/greenscreen/<name>.mp4 (from @igreenscreenthings). The least-used template goes next, so the
same one never repeats until all were used. Thursday: "box_reveal" with this week's best new card; other days a
meme template with this week's newest card not used yet, else a famous card. One a day from 20:00 BDT.

    python -m fmm.greenscreen test [template] [card png]   -> output/gs_test.mp4 (build only, never posts)
"""
import datetime as dt, json, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
DIR = ROOT / "assets" / "greenscreen"
HOUR = 20  # BDT: between the 16:00 and 22:00 slots
SKIP = {"its_time_cats", "test_box_henry"}  # its_time_cats ends on the account's own promo slide
# where the card goes (720x1280 frame): (centre x, centre y, card height); default = upper middle, behind the subject
PLACE = {"box_reveal": (360, 640, 560), "boxer_tv": (400, 730, 470)}
KEY = {"box_reveal": "0x00FF00", "boxer_tv": "0x00FF00"}  # others: colour read from the frame corner (green or blue)
W, H = 720, 1280


def templates():
    return sorted(p.stem for p in DIR.glob("*.mp4") if p.stem not in SKIP)


def key_colour(src):
    """Corner pixel of the middle frame -> 0xRRGGBB (green or blue screen)."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", "1", "-i", str(src), "-frames:v", "1", "-vf", "crop=4:4:2:2,scale=1:1",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return "0x%02X%02X%02X" % tuple(raw[:3]) if len(raw) >= 3 else "0x00FF00"


def banner(text, out):
    """Hook text on top (PIL: ffmpeg drawtext has no fonts on this setup)."""
    from fmm.brand import font, wrap
    im = Image.new("RGBA", (W, 260), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = font("Anton-Regular.ttf", 64)
    y = 40
    for ln in wrap(d, text.upper(), f, W - 60)[:2]:
        d.text((W // 2, y), ln, font=f, fill=(255, 255, 255), anchor="mt", stroke_width=5, stroke_fill=(0, 0, 0)); y += 80
    im.save(out)
    return out


def make(template, card, hook, out):
    src = DIR / f"{template}.mp4"
    cx, cy, ch = PLACE.get(template, (360, 390, 540))
    ban = banner(hook, Path(out).with_suffix(".banner.png"))
    key = KEY.get(template) or key_colour(src)
    sim = "0.12" if key.endswith("FF") and not key.startswith("0x00FF") else "0.18"  # blue keys need a tighter match
    fc = (f"color=c=0x0b0f1a:s={W}x{H}:r=30[bg];[1]scale=-2:{ch}[c];[bg][c]overlay={cx}-w/2:{cy}-h/2[b];"
          f"[0]scale={W}:{H},chromakey={key}:{sim}:0.08[k];[b][k]overlay=shortest=1[v];[v][2]overlay=0:0[o]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-loop", "1", "-i", str(card), "-loop", "1", "-i", str(ban),
                    "-filter_complex", fc, "-map", "[o]", "-map", "0:a?", "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-shortest", str(out)], check=True)
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(out)],
                               capture_output=True, text=True).stdout or 4)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{dur * 0.6:.2f}", "-i", str(out), "-frames:v", "1", "-q:v", "2",
                    str(Path(out).with_name(Path(out).stem + "_cover.jpg"))], check=True)  # cover never black
    ban.unlink(missing_ok=True)
    return Path(out)


def pick(state, thursday):
    used = state.setdefault("gs_used", {})  # template -> times used (dict: state saves merge dicts safely)
    if thursday and (DIR / "box_reveal.mp4").exists():
        return "box_reveal"
    last = state.get("gs_last")
    pool = [t for t in templates() if t != last and t != "box_reveal"]
    return min(pool, key=lambda t: (used.get(t, 0), t))


def card_for(state):
    """This week's best new confirmed card not used here yet, else a famous card (stop-game star list)."""
    from fmm import slots, renderz, cardstats
    done = state.setdefault("gs_cards", {})
    week_ago = (dt.datetime.now(dt.UTC) - dt.timedelta(days=7)).strftime("%Y-%m-%dT%H:%M:%S")
    try:
        fresh, _, _ = slots.latest_players()
    except Exception:
        fresh = {}
    new = sorted((p for p in slots.confirmed_only(fresh).values() if (p.get("added") or "") >= week_ago
                  and str(p["id"]) not in done), key=lambda p: -(p.get("ovr") or 0))
    for p in new:
        try:
            path = renderz.CARDS / f"{p['id']}.png"
            if path.exists() or slots.ensure_card(p, fresh):
                return {**p, "card": str(path)}, True
        except Exception:
            continue
    cards = cardstats.load(max_age_days=30)
    for name in slots.STOP_GAME_STARS:
        c = max((c for c in cards if c.get("name") == name and str(c["id"]) not in done), key=lambda c: c["ovr"], default=None)
        if c and (renderz.CARDS / f"{c['id']}.png").exists():
            return {**c, "card": str(renderz.CARDS / f"{c['id']}.png")}, False
    return None, False


def hook_for(template, p, new):
    name = f"{p['ovr']} {p['name']}"
    if template == "box_reveal":
        return f"New {name} just dropped" if new else "What's in the box?"  # 31 Dec: an old card was called new
    return f"Me when I pack {name}" if new else f"Me seeing {name} in my squad"


def post_due(now=None):
    from fmm import poster, slots
    now = now or dt.datetime.now(dt.timezone(dt.timedelta(hours=6)))
    if now.hour < HOUR or now.hour >= 22:
        return None
    st = slots.load_state()
    if st.get("gs_day") == now.date().isoformat():
        return None
    p, new = card_for(st)
    if not p:
        return None
    t = pick(st, now.weekday() == 3)
    (ROOT / "output").mkdir(exist_ok=True)  # 12 Dec: missing in the cloud (gitignored) -> it had never posted
    out = make(t, p["card"], hook_for(t, p, new), ROOT / "output" / f"gs_{t}.mp4")
    who = f"{p['ovr']} {p.get('pos', '')} {p['name']}".replace("  ", " ")
    cap = (f"{hook_for(t, p, new)} 😂\n\nWould you take {who}? Yes or no 👇\n\n#FCMobile #EAFC #FCMobileMemes #FMM"
           if t != "box_reveal" else
           (f"📦 New card reveal: {who} 🔥\n\nIs it worth your gems? 👇\n\n#NewCard" if new else
            f"📦 What's in the box? {who} 🔥\n\nKeep him or open another one? 👇\n\n#PackOpening") + " #FCMobile #EAFC #FMM")
    res = poster.post("reel", out, cap, "both", "greenscreen")
    st = slots.load_state()
    used = st.setdefault("gs_used", {})
    used[t] = used.get(t, 0) + 1
    st["gs_last"], st["gs_day"] = t, now.date().isoformat()
    st.setdefault("gs_cards", {})[str(p["id"])] = now.date().isoformat()
    slots.STATE.write_text(json.dumps(st, indent=1, ensure_ascii=False), encoding="utf-8")
    return res


if __name__ == "__main__":
    if sys.argv[1:2] == ["test"]:
        t = sys.argv[2] if len(sys.argv) > 2 else pick({}, False)
        card = sys.argv[3] if len(sys.argv) > 3 else str(ROOT / "assets" / "cards" / "rz" / "30924064.png")
        print(make(t, card, hook_for(t, {"ovr": 124, "name": "Henry"}, True), ROOT / "output" / "gs_test.mp4"))
