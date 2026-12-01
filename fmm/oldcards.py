"""Old card battles (owner 2 Dec): real FIFA Mobile 18/19 card art from the archived FIFARenderZ CDN.
Made on the PC (`python -m fmm.oldcards make`) into assets/oldcards/ + content/oldcards.json (the cloud may not
reach the CDN); the cloud posts the next one Wed + Sun from 20:30 BDT (owner 2 Dec: twice a week) as a 6 s Reel, its own slot.
Old cards show year + club only (their ratings can't be cross-checked); the 'now' card is a confirmed FC Mobile card."""
import datetime as dt, json, requests
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "oldcards"
QUEUE = ROOT / "content" / "oldcards.json"
CDN = "https://cdn-p2.frzdb.net/fifamobile/images/"
# (EA id, name in our card list, short name, 2018 club, EA club logo id)
OLD = [(158023, "Messi", "MESSI", "BARCELONA", 241), (190871, "Neymar Jr", "NEYMAR", "PSG", 73),
       (231747, "Mbappé", "MBAPPÉ", "PSG", 73), (202126, "Kane", "KANE", "SPURS", 18),
       (209331, "Salah", "SALAH", "LIVERPOOL", 9), (192985, "De Bruyne", "DE BRUYNE", "MAN CITY", 10),
       (188545, "Lewandowski", "LEWANDOWSKI", "BAYERN", 21), (177003, "Modrić", "MODRIĆ", "REAL MADRID", 243)]


# owner 2 Dec: 2018 legend vs 2026 star, same position: (EA id, short, 2018 club, logo id, now name, now short)
LEGEND_VS = [(158023, "MESSI", "BARCELONA", 241, "Lamine Yamal", "YAMAL"),
             (20801, "CR7", "REAL MADRID", 243, "Mbappé", "MBAPPÉ"),
             (190871, "NEYMAR", "PSG", 73, "Vini Jr.", "VINI JR"),
             (188545, "LEWANDOWSKI", "BAYERN", 21, "Haaland", "HAALAND"),
             (177003, "MODRIĆ", "REAL MADRID", 243, "Pedri", "PEDRI"),
             (192985, "DE BRUYNE", "MAN CITY", 10, "Bellingham", "BELLINGHAM"),
             (209331, "SALAH", "LIVERPOOL", 9, "Olise", "OLISE"),
             (155862, "RAMOS", "REAL MADRID", 243, "van Dijk", "VAN DIJK"),
             (192119, "COURTOIS", "CHELSEA", 5, "Donnarumma", "DONNARUMMA")]


def get(path):
    f = OUT / "_src" / path.replace("/", "_")
    if not f.exists():
        f.parent.mkdir(parents=True, exist_ok=True)
        r = requests.get(CDN + path, timeout=60)
        r.raise_for_status()
        f.write_bytes(r.content)
    return Image.open(f).convert("RGBA")


def old_card(eid, club):
    from fmm.brand import font
    c = get("backgrounds_18/backgrounds_MR4.png").resize((768, 768), Image.LANCZOS)
    c.alpha_composite(get(f"players_18/p{eid}_AS.png").resize((768, 768), Image.LANCZOS))
    c.alpha_composite(get(f"clubLogos_18/{club}.png").resize((110, 110)), (160, 250))
    ImageDraw.Draw(c).text((215, 190), "2018", font=font("Anton-Regular.ttf", 90), fill="white", anchor="mm",
                           stroke_width=4, stroke_fill="black")
    return c


def vs(img, cx=540, cy=660, r=78):
    """Owner 2 Dec: big 'VS' badge between the two cards."""
    from fmm.brand import font
    d = ImageDraw.Draw(img)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(220, 30, 40), outline=(255, 255, 255), width=8)
    d.text((cx, cy + 4), "VS", font=font("Anton-Regular.ttf", 92), fill="white", anchor="mm", stroke_width=4, stroke_fill="black")


def battle(left, right, title, sub, lab_l, lab_r, out):
    from fmm.brand import font, LOGO
    W, H = 1080, 1350
    img = Image.new("RGB", (W, H), (8, 10, 16))
    d = ImageDraw.Draw(img)
    lg = Image.open(LOGO).convert("RGBA"); lg.thumbnail((150, 75)); img.paste(lg, (W - lg.width - 24, 20), lg)
    d.text((W // 2, 165), title, font=font("Anton-Regular.ttf", 86 if len(title) < 24 else 70), fill=(255, 215, 0),
           anchor="mm", stroke_width=5, stroke_fill="black")
    d.text((W // 2, 265), sub, font=font("Anton-Regular.ttf", 64), fill="white", anchor="mm")
    for i, (c, t) in enumerate([(left, lab_l), (right, lab_r)]):
        c = c.copy(); c.thumbnail((530, 640), Image.LANCZOS)
        x = 5 + i * 540 + (530 - c.width) // 2
        img.paste(c, (x, 380 + (560 - c.height) // 2), c)
        d.text((5 + i * 540 + 265, 975), t, font=font("Anton-Regular.ttf", 40), fill="white", anchor="mm")
    vs(img)
    d.rounded_rectangle((W // 2 - 330, 1080, W // 2 + 330, 1170), 20, fill=(40, 120, 255))
    d.text((W // 2, 1125), "COMMENT: THEN OR NOW?", font=font("Anton-Regular.ttf", 58), fill="white", anchor="mm")
    img.save(out, quality=95)
    return out


def make():
    """PC: render every battle whose 'now' card is confirmed; queue them (CR7 Madrid vs Juve first)."""
    from fmm import slots, versions
    from fmm.brand import load_card
    OUT.mkdir(parents=True, exist_ok=True)
    q = json.loads(QUEUE.read_text(encoding="utf-8")) if QUEUE.exists() else {"queue": []}
    have = {x["file"] for x in q["queue"]}
    lib = slots.confirmed_only(versions.library())
    for eid, name, short, club_name, club in OLD:
        import unicodedata
        f = unicodedata.normalize("NFKD", short.lower().replace(" ", "_")).encode("ascii", "ignore").decode() + "_then_now.png"
        if f in have:
            continue
        now = sorted([p for p in lib.values() if p.get("name") == name and (slots.renderz.CARDS / f"{p['id']}.png").exists()],
                     key=lambda p: -p["ovr"])
        if not now:
            print("no confirmed card image for", name); continue
        n = now[0]
        battle(old_card(eid, club), load_card(str(slots.renderz.CARDS / f"{n['id']}.png")), f"{short} 2018 vs {short} NOW",
               "WHICH CARD WAS BETTER?", f"FIFA MOBILE 18 · {club_name}", f"FC MOBILE · {n['ovr']} OVR", OUT / f)
        q["queue"].append({"file": f, "title": f"{short.title()} 2018 vs {short.title()} now",
                           "tag": short.title().replace(" ", "")})
        print("made", f)
    for eid, short, club_name, club, now_name, now_short in LEGEND_VS:
        import unicodedata
        f = unicodedata.normalize("NFKD", f"{short}_vs_{now_short}".lower().replace(" ", "_")).encode("ascii", "ignore").decode() + ".png"
        if f in have:
            continue
        now = sorted([p for p in lib.values() if p.get("name") == now_name and (slots.renderz.CARDS / f"{p['id']}.png").exists()],
                     key=lambda p: -p["ovr"])
        if not now:
            print("no confirmed card image for", now_name); continue
        n = now[0]
        try:
            old = old_card(eid, club)
        except Exception as ex:
            print("no 2018 card for", short, str(ex)[:60]); continue
        battle(old, load_card(str(slots.renderz.CARDS / f"{n['id']}.png")), f"{short} 2018 vs {now_short} NOW",
               "WHO WAS BETTER?", f"FIFA MOBILE 18 · {club_name}", f"FC MOBILE · {n['ovr']} OVR", OUT / f)
        q["queue"].append({"file": f, "title": f"{short.title()} 2018 vs {now_short.title()} now",
                           "tag": now_short.title().replace(" ", "")})
        print("made", f)
    QUEUE.write_text(json.dumps(q, indent=1, ensure_ascii=False), encoding="utf-8")


def post_due(now):
    from fmm import poster, slots
    if now.weekday() not in (2, 6) or (now.hour, now.minute) < (20, 30) or now.hour >= 23 or not QUEUE.exists():
        return None
    st = slots.load_state()
    done = st.setdefault("oldcards_done", {})
    todo = [x for x in json.loads(QUEUE.read_text(encoding="utf-8"))["queue"] if x["file"] not in done]
    if not todo or now.date().isoformat() in done.values():
        return None
    it = todo[0]
    cap = (f"{it['title']}: which card was better? 🤔\n\nOld card from FIFA Mobile, new one from FC Mobile 👀\n"
           f"Comment THEN or NOW 👇\n\n#FCMobile #FIFAMobile #{it['tag']} #FMM")
    res = poster.post("photo", OUT / it["file"], cap, "both", "oldcards")
    st = slots.load_state()
    st.setdefault("oldcards_done", {})[it["file"]] = now.date().isoformat()
    slots.STATE.write_text(json.dumps(st, indent=1, ensure_ascii=False), encoding="utf-8")
    return res


if __name__ == "__main__":
    import sys
    if sys.argv[1:2] == ["make"]:
        make()
