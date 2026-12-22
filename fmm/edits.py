"""Two RADAR Reel formats (owner said yes 22 Dec): "Prime Messi" edit (Fri 16:00) and "Card vs real life" (Sat 16:00).
One of each a week, instead of one VS and one legend duel. n-th post = n-th entry, so only add at the end.
Old-card pictures: assets/prime/<key>_<year>.png (FIFA Mobile 18-20). Facts are well-known records, checked by hand."""
import json, math
from PIL import Image, ImageDraw, ImageEnhance, ImageOps
from fmm import cardstats, fmf, motion, renderz, slots, vs
from fmm.motion import (ANTON, BLACK, GOLD, GREEN, RED, RH, RW, WHITE, background, ease_out, glow_behind, paste_center,
                        shake, sparkles, text_layer)

PRIME = [("Messi", "messi", "MESSI", "91 GOALS", "IN ONE YEAR (2012)"),
         ("C. Ronaldo", "cr7", "RONALDO", "17 GOALS", "IN ONE CHAMPIONS LEAGUE (2014)"),
         ("Neymar Jr", "neymar", "NEYMAR", "79 GOALS", "BRAZIL'S ALL-TIME RECORD"),
         ("Mbappé", "mbappe", "MBAPPÉ", "3 GOALS", "IN A WORLD CUP FINAL (2022)"),
         ("Salah", "salah", "SALAH", "32 GOALS", "FIRST LIVERPOOL LEAGUE SEASON"),
         ("Kane", "kane", "KANE", "36 GOALS", "FIRST BUNDESLIGA SEASON"),
         ("De Bruyne", "kdb", "DE BRUYNE", "20 ASSISTS", "IN ONE LEAGUE SEASON (2020)"),
         ("Modrić", "modric", "MODRIĆ", "BALLON D'OR", "ENDED THE MESSI + CR7 RUN (2018)")]
CAPTION = {"messi": "91 goals in one year (2012)", "cr7": "17 goals in one Champions League season (2013/14)",
           "neymar": "79 goals, Brazil's all-time record", "mbappe": "A hat-trick in a World Cup final (2022)",
           "salah": "32 goals in his first Liverpool league season", "kane": "36 goals in his first Bundesliga season",
           "kdb": "20 assists in one Premier League season (2019/20)", "modric": "The Ballon d'Or that ended the Messi and Ronaldo run (2018)"}
# (card name, title, year, three short lines); the third one of a set asks TOO LOW?
REAL = [[("Henry", "THIERRY HENRY", "2002", ["RAN FROM HIS", "OWN HALF VS", "SPURS. GOAL."]),
         ("Ronaldinho", "RONALDINHO", "2005", ["REAL MADRID", "FANS STOOD UP", "TO CLAP HIM"]),
         ("Maradona", "MARADONA", "1986", ["BEAT HALF THE", "ENGLAND TEAM", "IN ONE RUN"])],
        [("Zidane", "ZIDANE", "2002", ["LEFT-FOOT", "VOLLEY IN THE", "UCL FINAL"]),
         ("van Basten", "VAN BASTEN", "1988", ["IMPOSSIBLE", "VOLLEY IN THE", "EURO FINAL"]),
         ("Ronaldo", "R9 RONALDO", "2002", ["8 GOALS IN", "ONE WORLD", "CUP"])],
        [("Kaká", "KAKÁ", "2007", ["SCORED TWICE", "AT OLD", "TRAFFORD"]),
         ("Gerrard", "GERRARD", "2005", ["STARTED THE", "ISTANBUL", "COMEBACK"]),
         ("Pelé", "PELÉ", "1958", ["2 GOALS IN A", "WORLD CUP", "FINAL AT 17"])],
        [("Pirlo", "PIRLO", "2012", ["PANENKA VS", "ENGLAND AT", "THE EUROS"]),
         ("Xavi", "XAVI", "2009", ["RAN THE 6-2", "WIN AT THE", "BERNABÉU"]),
         ("Beckenbauer", "BECKENBAUER", "1970", ["PLAYED ON", "WITH HIS ARM", "IN A SLING"])],
        [("Cafu", "CAFU", "2002", ["3 WORLD CUP", "FINALS IN", "A ROW"]),
         ("Lahm", "LAHM", "2014", ["LIFTED THE", "WORLD CUP AS", "CAPTAIN"]),
         ("Maldini", "MALDINI", "2007", ["5TH EUROPEAN", "CUP, AGED", "38"])]]
LABEL = {"dri": "DRIBBLING", "sho": "SHOT POWER", "spd": "SPRINT SPEED", "acc": "ACCELERATION", "fin": "FINISHING",
         "vis": "VISION", "spa": "SHORT PASS", "lpa": "LONG PASS", "bac": "BALL CONTROL", "lsa": "LONG SHOTS"}


def A(s): return motion.font(ANTON, s)
def txt(f, s, y, size, col=WHITE, k=1.0, x=RW/2, maxw=1000, stroke=6):
    im = text_layer(s, A(size), col, stroke, BLACK)
    if im.width > maxw: im = im.resize((maxw, int(im.height*maxw/im.width)), Image.LANCZOS)
    paste_center(f, im, x, y, scale=k)
def slam(t, t0): return 1 + 1.4*(1-ease_out((t-t0)/.16))
def dark(col=(8, 8, 12)): return Image.new("RGBA", (RW, RH), col+(255,))
def load(p, h):
    im = Image.open(p).convert("RGBA"); im = im.crop(im.getbbox()); return im.resize((int(im.width*h/im.height), h), Image.LANCZOS)


def sc_prime(s):
    now = load(s["card"], 900); big = load(s["card"], 1050)
    g = big.getchannel("A"); grey = ImageEnhance.Contrast(ImageOps.grayscale(big.convert("RGB"))).enhance(1.35).convert("RGBA"); grey.putalpha(g)
    olds = [(load(p, 820), y) for p, y in s["olds"]]
    glow = glow_behind(now, (255, 190, 40), 40, 200)
    T1, STEP, T3 = 1.5, .42, 1.5+.42*len(olds); T4 = T3+1.7; dur = T4+4.2
    s["ev"] = [(0,"impact",.8),(.75,"impact",.5)]+[(T1+i*STEP,"flip",.9) for i in range(len(olds))]+[(T1+i*STEP,"impact",.5) for i in range(len(olds))]+[(T3,"impact",.9),(T3+.55,"stamp",.8),(T3+.7,"riser",.7),(T4,"impact",1.0),(T4+.05,"sparkle",.7)]+[(T4+.7+i*.45,"stamp",.8) for i in range(3)]
    def draw(t):
        if t < T1:                                   # hook: grey giant, heartbeat zoom
            f = dark(); b = max(0, 1-((t % .75)/.25))*.05
            paste_center(f, grey, RW/2, 1040, scale=.80+.05*t+b)
            txt(f, "PRIME " + s["name"], 495, 190, WHITE); txt(f, "WAS NOT HUMAN", 1405, 110, RED)
            return shake(f, t, 0, 18)
        if t < T3:                                   # old cards on the beat
            i = min(len(olds)-1, int((t-T1)/STEP)); u = t-T1-i*STEP; im, y = olds[i]
            f = dark((120, 0, 20) if i % 2 else (10, 10, 40))
            paste_center(f, im, RW/2, 1000, scale=1.18-.14*ease_out(u/.2), rot=(-5 if i % 2 else 5)*(1-ease_out(u/.2)))
            txt(f, str(y), 500, 150, GOLD)
            if u < .07: f.alpha_composite(Image.new("RGBA", f.size, (255, 255, 255, 150)))
            return shake(f, u, 0, 16, .2)
        if t < T4:                                   # the number
            f = dark(); u = t-T3; paste_center(f, grey, RW/2, 960, scale=1+.05*u, alpha=.28)
            txt(f, s["big"], 860, 300, GOLD, slam(t, T3))
            if u > .55: txt(f, s["small"], 1090, 120, WHITE, slam(t, T3+.55))
            return shake(f, u, .16, 26)
        f = background("event"); u = t-T4            # drop: today's card in full colour
        paste_center(f, glow, RW/2, 940, scale=.86*(1+.5*(1-ease_out(u/.18)))*(1+.012*math.sin(u*5)))
        txt(f, f"AND STILL {s['ovr']}", 470, 150, GOLD)
        for i, (lab, v) in enumerate(s["stats"]):
            if u > .7+i*.45:
                x = 200+i*340; k = slam(u, .7+i*.45)
                d = ImageDraw.Draw(f); d.rounded_rectangle((x-155, 1285, x+155, 1445), 22, fill=(8, 8, 12, 255), outline=GOLD, width=5)
                txt(f, str(v), 1345, 92, GOLD, k, x); txt(f, lab, 1412, 40, WHITE, 1, x, stroke=2)
        sparkles(f, u, RW/2, 960, 430, 480)
        if u < .1: f.alpha_composite(Image.new("RGBA", f.size, (255, 255, 255, 190)))
        return shake(f, u, 0, 34, .4)
    return dur, draw

# ---------- 2. CARD vs REAL LIFE ----------
def sc_real(s):
    per = 3.7; it = s["items"]; ims = [load(x["card"], 570) for x in it]; dur = per*len(it)
    s["ev"] = [e for i in range(len(it)) for e in ((i*per,"whoosh",.7),(i*per+.12,"flip",.8),(i*per+1.0,"impact",.8),(i*per+2.2,"stamp",1.0))]
    L = Image.new("RGBA", (RW, RH), (18, 40, 120, 255)); ImageDraw.Draw(L).polygon([(600, 0), (RW, 0), (RW, RH), (480, RH)], fill=(150, 12, 40, 255))
    def draw(t):
        i = min(len(it)-1, int(t/per)); u = t-i*per; x = it[i]; f = L.copy(); d = ImageDraw.Draw(f)
        txt(f, x["name"], 490, 130, WHITE)
        d.rounded_rectangle((60, 575, 500, 655), 18, fill=BLACK); txt(f, "THE CARD", 615, 56, (120, 180, 255), 1, 280, stroke=0)
        d.rounded_rectangle((580, 575, 1020, 655), 18, fill=BLACK); txt(f, "REAL LIFE", 615, 56, GOLD, 1, 800, stroke=0)
        paste_center(f, ims[i], 270-(1-ease_out(u/.25))*400, 985)
        d.rounded_rectangle((40, 1310, 500, 1435), 18, fill=BLACK, outline=(120, 180, 255), width=4)
        txt(f, x["ps"], 1372, 62, WHITE, 1, 270, 420, 0)
        k = slam(u, 1.0) if u > 1 else 0
        if k:
            txt(f, x["year"], 800, 170, GOLD, k, 800, 420)
            for j, l in enumerate(x["fact"]): txt(f, l, 945+j*88, 74, WHITE, 1, 800, 440)
        else: txt(f, "?", 960, 420, WHITE, 1+.04*math.sin(u*14), 800)
        if u > 2.2:
            st = text_layer(x["verdict"], A(92), GREEN, 6, BLACK); d.rounded_rectangle((570, 1310, 1030, 1435), 18, fill=BLACK, outline=GREEN, width=6)
            if st.width > 420: st = st.resize((420, int(st.height*420/st.width)), Image.LANCZOS)
            paste_center(f, st, 800, 1372, scale=slam(u, 2.2))
        return shake(f, u, 1.0, 14, .25)
    return dur, draw


motion.SCENES.update(prime=sc_prime, real=sc_real)


def card(c):
    path = renderz.CARDS / f"{c['id']}.png"
    if not path.exists():
        renderz.CARDS.mkdir(parents=True, exist_ok=True)
        fmf.build_card({**c, "layout": {}, "colors": {}}).save(path)
    return str(path)


def ready(ctype):
    """(n-th turn, confirmed cards)."""
    from fmm.poster import LOG
    log = json.loads(LOG.read_text(encoding="utf-8")) if LOG.exists() else []
    return (sum(1 for e in log if e.get("type") == ctype),
            list(slots.confirmed_only({c["id"]: c for c in cardstats.load()}).values()))


def build_prime(outdir):
    n, cards = ready("prime")
    for k in range(len(PRIME)):
        name, key, title, big, small = PRIME[(n + k) % len(PRIME)]
        c = vs.best(cards, name)
        olds = [(str(p), int(p.stem[-4:])) for p in sorted((slots.ROOT / "assets" / "prime").glob(f"{key}_*.png"))]
        if c and olds:
            break
    else:
        raise RuntimeError("no prime card")
    top = sorted((s for s in LABEL if c["stats"].get(s)), key=lambda s: -c["stats"][s])[:3]
    reel = {"id": "slot", "outro": False, "voice": "oldcards", "scenes": [{"scene": "prime", "card": card(c), "name": title,
            "ovr": c["ovr"], "olds": olds, "big": big, "small": small, "stats": [(LABEL[s], c["stats"][s]) for s in top]}]}
    media = motion.render_reel(reel, outdir)
    say = slots.SAY.get(name, name)
    fact = CAPTION[key]
    caption = (f"Prime {say} was not human 🐐🔥\n\n{fact}. "
               f"Today: {c['ovr']} {c['pos']} in FC Mobile.\n\nWhich player's prime should we do next? 👇\n\n{slots.TAGS}")
    return media, caption, [c]


def build_real(outdir):
    n, cards = ready("real")
    pdb = json.loads(renderz.DB.read_text(encoding="utf-8"))["players"]
    items, used = [], []
    for name, title, year, fact in REAL[n % len(REAL)]:
        c = vs.best(cards, name)
        if not c:
            continue
        i = str(c["id"])
        ps = next((v for v in ((pdb.get(j) or {}).get("playstyles") for j in (i, i.lstrip("f"), "f" + i.lstrip("f"))) if v), [])
        ps = sorted(ps, key=lambda x: ("TRICKSTER" in x.upper(), x[-1:].isdigit() and int(x[-1])), reverse=True)  # the skill people know first
        style = ps[0].upper().removeprefix("PLAYSTYLE_").rstrip("_0123456789").replace("_", " ") if ps else f"{c['ovr']} {c['pos']}"
        items.append({"card": card(c), "name": title, "ps": style, "year": year, "fact": fact, "verdict": "LEGIT"})
        used.append(c)
    if len(items) < 2:
        raise RuntimeError("no real-life cards")
    items[-1]["verdict"] = "TOO LOW?"
    media = motion.render_reel({"id": "slot", "outro": False, "voice": "legendvs", "scenes": [{"scene": "real", "items": items}]}, outdir)
    names = ", ".join(slots.SAY.get(c["name"], c["name"]) for c in used[:-1]) + " and " + slots.SAY.get(used[-1]["name"], used[-1]["name"])
    caption = (f"Did EA get these cards right? Card vs real life 👀\n\n{names}: the FC Mobile card next to the real moment."
               f"\n\nWhose card should be higher? 👇\n\n{slots.TAGS}")
    return media, caption, used
