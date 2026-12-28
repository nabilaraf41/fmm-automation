"""Pack video thumbnails (28 Dec study): ATB's shocked face half the picture, the wanted card crossed out, one number, 2-3 words.
python -m fmm.packthumb -> output/pack100/draft_long_cover.jpg (16:9) + draft_short_cover.jpg (9:16)"""
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
from fmm.brand import load_card
from fmm.packvideo import OUT, CARD, ROOT
from fmm.thumb import big_text

FACE = ROOT / "assets" / "atb" / "thumb_shocked2.png"
Y, W_, R = (255, 225, 0), (255, 255, 255), (255, 45, 45)


def glow(img, im, x, y, col, blur=26, grow=1.9):
    pad = blur * 3
    g = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    g.paste(Image.new("RGBA", im.size, col + (255,)), (pad, pad), im); g = g.filter(ImageFilter.GaussianBlur(blur))
    g.putalpha(g.getchannel("A").point(lambda v: int(min(255, v * grow))))
    img.alpha_composite(g, (max(0, x - pad), max(0, y - pad)), (max(0, pad - x), max(0, pad - y)))
    img.alpha_composite(im, (max(0, x), max(0, y)), (max(0, -x), max(0, -y)))


def bg(w, h):
    """The draft screen's own ice-blue background, bright, with rays."""
    im = Image.new("RGBA", (w, h), (10, 60, 130, 255)); d = ImageDraw.Draw(im)
    import math
    cx, cy, L = w * .66, h * .5, w + h
    for i in range(0, 24, 2):
        a, b = math.radians(i * 15), math.radians(i * 15 + 15)
        d.polygon([(cx, cy), (cx + L * math.cos(a), cy + L * math.sin(a)), (cx + L * math.cos(b), cy + L * math.sin(b))], fill=(20, 120, 200, 255))
    v = Image.new("L", (w, h), 0); ImageDraw.Draw(v).ellipse((cx - w * .45, cy - h * .55, cx + w * .45, cy + h * .55), fill=200)
    im.paste(Image.new("RGBA", (w, h), (120, 235, 255, 255)), (0, 0), v.filter(ImageFilter.GaussianBlur(w // 9)))
    return im


def card(k, h, lock=False, rot=0):
    c = load_card(CARD[k]); c = c.resize((int(c.width * h / c.height), h), Image.LANCZOS)
    if lock:
        a = c.getchannel("A"); c = ImageEnhance.Brightness(c.convert("L").convert("RGBA")).enhance(.6); c.putalpha(a)
        d = ImageDraw.Draw(c)
        d.line((c.width * .16, h * .2, c.width * .84, h * .82), fill=R + (255,), width=h // 17)
        d.line((c.width * .84, h * .2, c.width * .16, h * .82), fill=R + (255,), width=h // 17)
    else:
        c = ImageEnhance.Color(ImageEnhance.Contrast(c).enhance(1.12)).enhance(1.25)
    return c.rotate(rot, expand=True, resample=Image.BICUBIC) if rot else c


def face(w):
    f = Image.open(FACE).convert("RGBA"); f = f.crop(f.getbbox())
    f = f.resize((w, int(f.height * w / f.width)), Image.LANCZOS)
    a = f.getchannel("A"); f = ImageEnhance.Brightness(ImageEnhance.Contrast(f.convert("RGB")).enhance(1.1)).enhance(1.15).convert("RGBA"); f.putalpha(a)
    return f


def wide():
    w, h = 1280, 720; img = bg(w, h)
    c = card("H", 520, lock=True); glow(img, c, 945 - c.width // 2, 170, R, 34, 2.2)
    f = face(760); glow(img, f, -70, h - f.height + 60, W_, 9, 2.5)
    t = big_text("110 DRAFTS", 190, Y, stroke=16, max_w=600); img.alpha_composite(t, (w - t.width - 4, -4))
    t = big_text("NO HYYPIÄ?!", 120, W_, stroke=14, max_w=620); img.alpha_composite(t, (640, h - t.height - 0))
    return img


def tall():
    w, h = 1080, 1920; img = bg(w, h)
    c = card("H", 760, lock=True); glow(img, c, w // 2 - c.width // 2, 590, R, 44, 2.2)
    f = face(1060); glow(img, f, 10, 1190, W_, 12, 2.5)
    t = big_text("110 DRAFTS", 260, Y, stroke=20, max_w=980); img.alpha_composite(t, ((w - t.width) // 2, 235))
    t = big_text("NO HYYPIÄ?!", 170, W_, stroke=16, max_w=860); img.alpha_composite(t, ((w - t.width) // 2, 460))
    return img


if __name__ == "__main__":
    a, b = wide(), tall()
    a.convert("RGB").save(OUT / "draft_long_cover.jpg", quality=93); b.convert("RGB").save(OUT / "draft_short_cover.jpg", quality=93)
    s = Image.new("RGB", (1280 + 405, 720 + 100)); s.paste(a.convert("RGB"), (0, 0)); s.paste(b.convert("RGB").resize((405, 720)), (1280, 0))
    s.paste(a.convert("RGB").resize((168, 94), Image.LANCZOS), (10, 723)); s.save(OUT / "covers.jpg", quality=90)
