"""Best formation Reels (owner 25 Dec: "make reels of the formation things"): one each for H2H, VSA and Manager Mode.
Countdown 3 -> 1 on a pitch filled with the best confirmed cards (his 87k Short and RUSHER FC's 285k Short have this shape).
Sources, checked 25 Dec: H2H = named most by this season's guides (RUSHER FC, FC Mads, Worldie Football, Total FC) + SportsDunia;
VSA = LIORPLAYS + SportsDunia (4-2-4), FC Omega (4-2-1-3), SportsDunia (4-1-2-1-2); Manager Mode = FC Mobile Forum's tactic guide."""
import math
from PIL import Image, ImageDraw
from fmm import edits, motion, slots
from fmm.edits import slam, txt
from fmm.motion import BLACK, GOLD, RED, RH, RW, WHITE, background, ease_out, paste_center, shake

PLAN = {"2026-12-25-1300": "H2H", "2026-12-27-1300": "VSA", "2026-12-29-1300": "MANAGER", "2027-01-01-1300": "BUDGET"}
BACK4 = [("GK", .5, .93), ("LB", .11, .70), ("CB", .37, .75), ("CB", .63, .75), ("RB", .89, .70)]
SHAPE = {
    "4-2-3-1 WIDE": [("CDM", .33, .54), ("CDM", .67, .54), ("LM", .12, .32), ("CAM", .5, .35), ("RM", .88, .32), ("ST", .5, .11)],
    "4-2-2-2": [("CDM", .33, .54), ("CDM", .67, .54), ("CAM", .15, .34), ("CAM", .85, .34), ("ST", .33, .11), ("ST", .67, .11)],
    "4-3-3 HOLDING": [("CDM", .5, .55), ("CM", .22, .42), ("CM", .78, .42), ("LW", .15, .16), ("ST", .5, .10), ("RW", .85, .16)],
    "4-2-4": [("CM", .33, .47), ("CM", .67, .47), ("LW", .11, .18), ("ST", .37, .12), ("ST", .63, .12), ("RW", .89, .18)],
    "4-2-1-3": [("CDM", .33, .55), ("CDM", .67, .55), ("CAM", .5, .35), ("LW", .15, .15), ("ST", .5, .10), ("RW", .85, .15)],
    "4-1-2-1-2 NARROW": [("CDM", .5, .56), ("CM", .19, .45), ("CM", .81, .45), ("CAM", .5, .33), ("ST", .3, .11), ("ST", .7, .11)],
    "4-3-3 ATTACK": [("CM", .22, .50), ("CM", .78, .50), ("CAM", .5, .36), ("LW", .15, .15), ("ST", .5, .10), ("RW", .85, .15)],
    "4-4-1-1": [("LM", .11, .45), ("CM", .37, .50), ("CM", .63, .50), ("RM", .89, .45), ("CAM", .5, .29), ("ST", .5, .08)],
}
# mode: on-screen title, first caption line, best first (formation, reason), closing tip
MODES = {
    "H2H": ("BEST H2H FORMATION", "Best formation for H2H right now ⚔️",
            [("4-2-3-1 WIDE", "two CDMs protect you, wide players run the counter"),
             ("4-2-2-2", "two strikers plus two CAMs, short passes through the middle"),
             ("4-3-3 HOLDING", "the safest one, the CDM stays home")],
            "Tip: save a second Game Plan. Losing late? Go Attacking. Winning? Go Defensive."),
    "VSA": ("BEST VSA FORMATION", "Best formation for VSA (VS Attack) 🚀",
            [("4-2-4", "four attackers up front, a scorer on every side"),
             ("4-2-1-3", "a CAM feeds three forwards"),
             ("4-1-2-1-2 NARROW", "two strikers close together for quick passes")],
            "Tip: in VSA your attackers matter more than your defence, so upgrade the front line first."),
    "MANAGER": ("BEST MANAGER MODE FORMATION", "Best formation for Manager Mode 🧠",
                [("4-3-3 ATTACK", "fast wings and a creative CAM"),
                 ("4-1-2-1-2 NARROW", "keeps the ball and plays through the middle"),
                 ("4-4-1-1", "underrated, very stable")],
                "Tip: keep passing distance at 1 or 2 and crossing at 1. Formations from FC Mobile Forum's tactic guide."),
}
BUDGETS = (15000, 30000, 60000)  # 26 Dec RADAR: cheap-team videos win ("F2P team with 30k shards" 719k)
MODES["BUDGET"] = ("BEST TEAM FOR YOUR SHARDS", "The best full team for 15,000, 30,000 and 60,000 Star Shards 💎", [("4-3-3 ATTACK", "")] * 3, "")
P0, P1, PX0, PX1 = 660, 1590, 40, RW - 40   # pitch box (ATB's clip is above it)


def team(shape, cards):
    """[(card, x, y)]: best confirmed card per position, famous names first on equal OVR, nobody twice."""
    used, out = set(), []
    fame = {n: i for i, n in enumerate(slots.STOP_GAME_STARS)}
    for pos, x, y in BACK4 + SHAPE[shape]:
        c = max((c for c in cards if c["pos"] == pos and c["name"] not in used), key=lambda c: (c["ovr"], -fame.get(c["name"], 999)))
        used.add(c["name"])
        out.append((c, x, y))
    return out


def budget_team(shape, budget, cards, step=50):
    """[(card, x, y)]: highest total OVR for at most `budget` shards, famous names first on equal OVR, nobody twice."""
    spots, best = BACK4 + SHAPE[shape], {0: (0, ())}
    for pos, _, _ in spots:
        seen, pool = {}, []
        for c in sorted((c for c in cards if c["pos"] == pos), key=lambda c: (-c["score"], c["shards"])):
            seen[c["score"]] = seen.get(c["score"], 0) + 1
            if seen[c["score"]] <= 3:  # the 3 cheapest of each level are enough
                pool.append(c)
        new = {}
        for spent, (total, team_) in best.items():
            for c in pool:
                s = spent - (-c["shards"] // step)
                if s * step <= budget and all(c["name"] != m["name"] for m in team_) and new.get(s, (-1,))[0] < total + c["score"]:
                    new[s] = (total + c["score"], team_ + (c,))
        best = new
    return [(c, x, y) for c, (_, x, y) in zip(max(best.values(), key=lambda b: b[0])[1], spots)]


def budget_cards():
    from fmm import shards
    rows = shards.forum_cards()
    ok, stars, out = shards.prices(rows), {shards.norm(n) for n in slots.STOP_GAME_STARS}, []
    for r in rows:
        n, art = shards.norm(r["player_name"]), r.get("card") or {}
        price = ok.get((n, r["ovr"], r["position"]))
        if n and price and art.get("cardArtBackgroundUrl") and (art.get("playerImage") or r.get("player_card")):
            out.append({"id": f"s{r['id']}", "name": r["player_name"], "ovr": r["ovr"], "pos": r["position"], "shards": price,
                        "score": r["ovr"] * 10 + 4 * (n in stars), "img_player": art.get("playerImage") or r.get("player_card"),
                        "img_bg": art["cardArtBackgroundUrl"]})
    return out


def sc_formation(s):
    per, n = 3.2, len(s["items"])
    pitch = Image.new("RGBA", (RW, RH), (0, 0, 0, 0))
    d = ImageDraw.Draw(pitch)
    d.rounded_rectangle((PX0, P0, PX1, P1), 34, fill=(16, 92, 44, 255), outline=WHITE, width=6)
    h = (P1 - P0) / 8
    for i in range(1, 8, 2):
        d.rectangle((PX0 + 6, P0 + i * h, PX1 - 6, P0 + (i + 1) * h), fill=(22, 110, 54, 255))
    my = (P0 + P1) / 2
    d.line((PX0, my, PX1, my), fill=WHITE, width=4)
    d.ellipse((RW/2 - 115, my - 115, RW/2 + 115, my + 115), outline=WHITE, width=4)
    for a, b in ((P0, P0 + 120), (P1 - 120, P1)):
        d.rectangle((RW/2 - 230, a, RW/2 + 230, b), outline=WHITE, width=4)
    teams = [[(edits.load(p, 205), PX0 + (PX1 - PX0) * x, P0 + (P1 - P0) * y) for p, x, y in it["team"]] for it in s["items"]]
    s["ev"] = [e for i in range(n) for e in ((i*per, "impact", .9), (i*per + .15, "flip", .8), (i*per + .5, "flip", .7), (i*per + .85, "flip", .7))]

    def draw(t):
        i = min(n - 1, int(t / per)); u = t - i * per; it = s["items"][i]
        f = background("event"); f.alpha_composite(pitch)
        txt(f, s["title"], 492, 92, WHITE)
        first = i == n - 1
        txt(f, it.get("label") or f"#{n - i}  {it['name']}", 590, 118, GOLD if first else (255, 90, 90), slam(u, 0) if u < .16 else 1)
        for k, (im, x, y) in enumerate(teams[i]):
            v = u - .1 * (k // 4) * 3.5 if i else 9      # frame 0 already shows a full team; later ones drop in line by line
            if v > 0:
                paste_center(f, im, x, y - (1 - ease_out(v / .2)) * 70, scale=1 + (.012 * math.sin(u * 5) if first else 0))
        return shake(f, u, 0, 20)
    return per * n + .4, draw


motion.SCENES.update(formation=sc_formation)


def build(mode, outdir):
    from fmm import cardstats
    cards = list(slots.confirmed_only({c["id"]: c for c in cardstats.load()}).values())
    title, hook, picks, tip = MODES[mode]
    if mode == "BUDGET":
        cards, items, lines = budget_cards(), [], []
        for b in BUDGETS:
            t = budget_team(picks[0][0], b, cards)
            best = [c for c, _, _ in t]
            items.append({"name": "", "label": f"{b:,} SHARDS", "team": [(edits.card(c), x, y) for c, x, y in t]})
            lines.append(f"💎 {b:,} shards = {sum(c['ovr'] for c in best) / 11:.0f} OVR team:\n" + ", ".join(f"{c['name']} {c['ovr']}" for c in best))
        media = motion.render_reel({"id": "slot", "outro": False, "voice": "budgetteam", "scenes": [
            {"scene": "formation", "title": title, "items": items}]}, outdir)
        return media, (f"{hook}\n\n" + "\n\n".join(lines) + "\n\nStar Signings prices from FC Mobile Forum.\n\n"
                       f"How many shards do you have right now? 👇\n\n{slots.TAGS}"), best
    items, best = [], None
    for name, _ in picks[::-1]:
        t = team(name, cards)
        items.append({"name": name, "team": [(edits.card(c), x, y) for c, x, y in t]})
        best = [c for c, _, _ in t]
    media = motion.render_reel({"id": "slot", "outro": False, "voice": "formation", "scenes": [
        {"scene": "formation", "title": title, "items": items}]}, outdir)
    caption = (hook + "\n\n" + "\n".join(f"{i + 1}. {n.title()}: {why}" for i, (n, why) in enumerate(picks))
               + f"\n\n{tip}\n\nWhich formation do you play? 👇\n\n{slots.TAGS}")
    return media, caption, best


if __name__ == "__main__":  # check: every shape has 11 players and every mode uses known shapes
    assert all(len(BACK4 + v) == 11 for v in SHAPE.values())
    assert all(n in SHAPE for m in MODES.values() for n, _ in m[2]) and set(PLAN.values()) <= set(MODES)
    print("formation: ok")
