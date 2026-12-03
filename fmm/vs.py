"""Numbered "X vs Y" Reels (RADAR 3 Dec: iStephan's "Ronaldo vs Haaland Part 9" 14x). Tue + Fri 17:00, instead of Choose 1.
Five stat rounds from the cards' real numbers (cardstats), best confirmed card of each player. Reel loops in 12 s."""
import json
from fmm import cardstats, fmf, motion, renderz, slots

PAIRS = [("C. Ronaldo", "Haaland"), ("Messi", "Lamine Yamal"), ("Neymar Jr", "Vini Jr."), ("Mbappé", "Kane"),
         ("C. Ronaldo", "Messi"), ("Ronaldinho", "Neymar Jr"), ("Maradona", "Messi"), ("Haaland", "Mbappé"),
         ("Zico", "Maradona"), ("Lamine Yamal", "Vini Jr."), ("Salah", "Vini Jr."), ("C. Ronaldo", "Mbappé")]
STATS = ("PAC", "SHO", "PAS", "DRI", "PHY")


def best(cards, name):
    own = [c for c in cards if c.get("name") == name and all(c.get("face", {}).get(s) for s in STATS)]
    return max(own, key=lambda c: (c["ovr"], sum(c["face"][s] for s in STATS))) if own else None


def pair(n):
    """n-th duel (0-based, repeats after the list): (part number, card a, card b)."""
    cards = list(slots.confirmed_only({c["id"]: c for c in cardstats.load()}).values())
    for k in range(len(PAIRS)):
        a, b = (best(cards, x) for x in PAIRS[(n + k) % len(PAIRS)])
        if a and b:
            for c in (a, b):
                path = renderz.CARDS / f"{c['id']}.png"
                if not path.exists():
                    renderz.CARDS.mkdir(parents=True, exist_ok=True)
                    fmf.build_card({**c, "layout": {}, "colors": {}}).save(path)
                c["card"] = str(path)
            return n + 1, a, b
    raise RuntimeError("no VS pair with stats")


def build(outdir):
    from fmm.poster import LOG
    log = json.loads(LOG.read_text(encoding="utf-8")) if LOG.exists() else []
    part, a, b = pair(sum(1 for e in log if e.get("type") == "vs"))
    na, nb = (slots.SAY.get(c["name"], c["name"]) for c in (a, b))
    reel = {"id": "slot", "outro": False, "voice": "vs", "scenes": [{"scene": "vs", "part": part, "stats": STATS,
            "names": (na, nb), "cards": (a["card"], b["card"]), "faces": (a["face"], b["face"])}]}
    media = motion.render_reel(reel, outdir)
    caption = (f"{na} vs {nb} Part {part}: who wins? 🆚🔥\n\n{a['ovr']} {a['pos']} {a['name']} vs {b['ovr']} {b['pos']} {b['name']}, "
               f"five stat rounds.\n\nWho do you want in Part {part + 1}? 👇\n\n{slots.TAGS}")
    return media, caption, a, b
