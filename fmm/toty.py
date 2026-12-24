"""TOTY 27 votes (owner said YES 25 Dec): the react-to-pick photo + Reel for one position, only real EA nominees.
Dates are in PLAN; they take that slot's place and end by themselves (EA voting closes 8 Jan 2027, 11:59 PM BDT).
Nominee list checked on games.gg, fifplay and unplayed.gg. EA has not announced the TOTY start date: never claim one."""
from fmm import atb

PLAN = {"2026-12-26-0700": "ST", "2026-12-28-0700": "RW", "2026-12-28-1600": "SNUB", "2026-12-30-0700": "CB",
        "2026-12-31-0700": "CM", "2027-01-02-0700": "LW", "2027-01-04-0700": "GK", "2027-01-04-1600": "LB",
        "2027-01-06-0700": "CDM"}
# key: title, first caption line, cards (name, position), ATB voice lines
VOTES = {
    "ST": ("TOTY striker?", "Only one striker makes the Team of the Year 😳", [("Haaland", "ST"), ("Kane", "ST"), ("Mbappé", "ST")], ("toty_st", "toty_pick")),
    "RW": ("TOTY right wing?", "Yamal, Raphinha or Messi for Team of the Year? 🤯", [("Lamine Yamal", "RW"), ("Raphinha", "RW"), ("Messi", "RW")], ("toty_wing",)),
    "LW": ("TOTY left wing?", "Who gets the Team of the Year left wing? 🤔", [("Vini Jr.", "LW"), ("Kvaratskhelia", "LW"), ("Barcola", "LW")], ("toty_wing",)),
    "CM": ("TOTY midfielder?", "One midfielder, three monsters 😮‍💨", [("Vitinha", "CM"), ("Bellingham", "CM"), ("Pedri", "CM")], ("toty_mid",)),
    "CDM": ("TOTY CDM?", "Rodri, Rice or Kimmich for Team of the Year? 🛡️", [("Rodri", "CDM"), ("Rice", "CDM"), ("Kimmich", "CDM")], ("toty_mid",)),
    "CB": ("TOTY defender?", "Which centre back makes Team of the Year? 🧱", [("van Dijk", "CB"), ("Saliba", "CB"), ("Pacho", "CB")], ("toty_def",)),
    "LB": ("TOTY left back?", "The left back vote is harder than you think 😬", [("Nuno Mendes", "LB"), ("Cucurella", "LB"), ("Dimarco", "LB")], ("toty_def",)),
    "GK": ("TOTY goalkeeper?", "Who is the best goalkeeper of the year? 🧤", [("Unai Simón", "GK"), ("Courtois", "GK"), ("Kobel", "GK")], ("toty_predict", "toty_coming")),
    "SNUB": ("Not nominated!", "These three are not even on the TOTY list 😳", [("Hakimi", "RB"), ("Valverde", "RB"), ("Neymar Jr", "LW")], ("toty_snub",)),
}


def build(key):
    """(brand post, caption) for one vote. Also makes ATB say the matching line in its Reel."""
    from fmm import cardstats, edits, slots
    title, hook, want, voice = VOTES[key]
    cards = list(slots.confirmed_only({c["id"]: c for c in cardstats.load()}).values())
    three = [max((c for c in cards if c["name"] == n and c["pos"] == p), key=lambda c: c["ovr"]) for n, p in want]
    atb.VOICE["choose"] = atb._F(*voice)  # same process as the Reel; the post type stays "choose" so every platform rule applies
    post = {"id": "slot", "type": "pick3", "title": title, "subtitle": "Team of the Year vote" if key != "SNUB" else "Who deserved it most?",
            "cards": [edits.card(c) for c in three], "names": [c["name"] for c in three]}
    ask = "Who deserved a spot the most? React and tell me why 👇" if key == "SNUB" else \
        "React with your pick. The official vote is open inside FC Mobile until 8 January 👇"
    caption = (f"{hook}\n\n" + "\n".join(f"{e} {c['ovr']} {slots.SAY.get(c['name'], c['name'])}" for e, c in zip("❤️ 😮 😆".split(), three))
               + f"\n\n{ask}\n\n{slots.TAGS}")
    return post, caption


if __name__ == "__main__":  # check: every planned vote has 3 confirmed cards and its voice clip
    for k in VOTES:
        p, _ = build(k)
        assert len(p["cards"]) == 3 and all(c.exists() for c in atb.VOICE["choose"]), k
    assert set(PLAN.values()) <= set(VOTES)
    print("toty: ok")
