"""'CR7 vs CR7 JR' concept post (RADAR 2 Dec: Ronaldo x Ronaldo Jr Shorts got 28x a channel's usual views).
CR7 Jr has no FC Mobile card and is a minor -> his side is a dark silhouette card labelled FMM CONCEPT, never a face.
Own extra slot: Saturday from 20:30 BDT, once per pair, outside the 5 main slots and the daily extra."""
import datetime as dt, json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
PAIRS = [("C. Ronaldo 122 ST", "CR7", "CR7 JR"), ("Messi 122 RW", "MESSI", "THIAGO MESSI"),
         ("Zidane 124 CM", "ZIDANE", "ENZO ZIDANE"),
         ("Maldini 120 CB", "MALDINI", "DANIEL MALDINI"), ("Ronaldinho 120 LW", "DINHO", "JOAO MENDES")]
# (real confirmed card, dad's short name, son's name) - one pair a week, Saturdays


def silhouette(card):
    """The real card's shape filled near-black with a blue rim, '??' on it."""
    from fmm.brand import font
    a = card.split()[-1]
    s = Image.new("RGBA", card.size, (12, 14, 22, 255)); s.putalpha(a)
    rim = Image.new("RGBA", card.size, (40, 120, 255, 255)); rim.putalpha(a.filter(ImageFilter.GaussianBlur(14)))
    out = Image.alpha_composite(rim, s)
    d = ImageDraw.Draw(out)
    d.text((card.width // 2, card.height // 2), "??", font=font("Anton-Regular.ttf", card.height // 4),
           fill=(255, 255, 255), anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0))
    return out


def render(spec, dad, name, out):
    from fmm import atbmeme
    from fmm.brand import font, load_card, LOGO
    c = atbmeme.find_card(spec)
    if not c:
        raise ValueError(f"card not confirmed: {spec}")
    W, H = 1080, 1350
    img = Image.new("RGB", (W, H), (8, 10, 16))
    d = ImageDraw.Draw(img)
    d.text((W // 2, 120), f"{dad} vs {name}", font=font("Anton-Regular.ttf", 120 if len(dad + name) < 12 else 84), fill=(255, 215, 0), anchor="mm",
           stroke_width=6, stroke_fill=(0, 0, 0))
    d.text((W // 2, 235), "WHO WINS IN 10 YEARS?", font=font("Anton-Regular.ttf", 70), fill=(255, 255, 255), anchor="mm")
    card = load_card(c["card"]); card.thumbnail((480, 700), Image.LANCZOS)
    img.paste(card, (40, 380), card)
    sil = silhouette(card)
    img.paste(sil, (W - 40 - sil.width, 380), sil)
    d.text((40 + card.width // 2, 380 + card.height + 40), f"{c['ovr']} {c['name'].upper()}", font=font("Anton-Regular.ttf", 54),
           fill=(255, 255, 255), anchor="mm")
    d.text((W - 40 - sil.width // 2, 380 + sil.height + 40), f"?? {name}", font=font("Anton-Regular.ttf", 54),
           fill=(255, 255, 255), anchor="mm")
    d.rounded_rectangle((W // 2 - 190, H - 110, W // 2 + 190, H - 50), 14, fill=(40, 120, 255))
    d.text((W // 2, H - 80), "FMM CONCEPT", font=font("Anton-Regular.ttf", 44), fill=(255, 255, 255), anchor="mm")
    logo = Image.open(LOGO).convert("RGBA"); logo.thumbnail((150, 75))
    img.paste(logo, (W - logo.width - 24, 20), logo)
    img.save(out, quality=95)
    return out, c


def post_due(now):
    from fmm import poster, slots
    if now.weekday() != 5 or (now.hour, now.minute) < (20, 30) or now.hour >= 23:
        return None
    st = slots.load_state()
    done = st.setdefault("family_done", {})
    todo = [p for p in PAIRS if p[2] not in done]
    if not todo:
        return None
    spec, dad, name = todo[0]
    out = ROOT / "output" / "family.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    try:
        path, c = render(spec, dad, name, out)
    except ValueError as ex:  # card not confirmed / no image: skip this pair for good, next Saturday tries the next
        st["family_done"][name] = "skipped: " + str(ex)[:60]
        slots.STATE.write_text(json.dumps(st, indent=1, ensure_ascii=False), encoding="utf-8")
        return None
    cap = (f"{dad} vs {name}: who wins in 10 years? 🤔\n\nHis card here is our concept 👀\n"
           f"What OVR would his first card be? 👇\n\n#FCMobile #{dad.title()} #FCMobileMemes #FMM")
    res = poster.post("photo", path, cap, "both", "family")
    st = slots.load_state()
    st.setdefault("family_done", {})[name] = now.date().isoformat()
    slots.STATE.write_text(json.dumps(st, indent=1, ensure_ascii=False), encoding="utf-8")
    return res


if __name__ == "__main__":
    for i, pr in enumerate(PAIRS):
        print(render(*pr, ROOT / "output" / f"family_test{i}.png")[0])
