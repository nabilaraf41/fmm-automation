"""TOTY 27 votes (owner said YES 25 Dec): the react-to-pick photo + Reel for one position, only real EA nominees.
Dates are in PLAN; they take that slot's place and end by themselves (EA voting closes 8 Jan 2027, 11:59 PM BDT).
Nominee list checked on games.gg, fifplay and unplayed.gg. EA has not announced the TOTY start date: never claim one."""
import json
from fmm import atb

PLAN = {"2026-12-26-0700": "ST", "2026-12-28-0700": "RW", "2026-12-28-1600": "SNUB", "2026-12-30-0700": "CB",
        "2026-12-31-0700": "CM", "2027-01-02-0700": "LW", "2027-01-04-0700": "GK", "2027-01-04-1600": "LB",
        "2027-01-06-0700": "CDM",
        # owner 25 Dec: one TOTY 27 post every day. 22:00 concept cards (Mondays already have two votes); they stop when TOTY is out
        "2026-12-25-2200": "C_ATT", "2026-12-26-2200": "C_MID", "2026-12-27-2200": "C_DEF", 
        "2027-01-01-2200": "C_GK", 
        "2027-01-03-2200": "C_PSG", "2027-01-05-2200": "C_CDM", "2027-01-07-2200": "C_RW",
        "2027-01-08-2200": "C_ST", "2027-01-10-2200": "C_BACK", "2027-01-11-2200": "C_ENGLAND",
        "2027-01-13-2200": "C_MID2", "2027-01-14-2200": "C_LAST", "2027-01-15-2200": "C_FRANCE",
        "2027-01-16-2200": "C_ICON", "2027-01-17-2200": "C_MADRID", "2027-01-19-2200": "C_BARCA",
        "2027-01-20-2200": "C_LW", "2027-01-21-2200": "C_ICON2", "2027-01-22-2200": "C_ATT2"}  # 28 Dec: France made room for the pack Short
OVR = 126  # what creators expect (GreyFCM, Alexmobile07); the caption says it is not confirmed
BG = "https://cdn.fcmobileforum.com/card-art/proto_PLAYERS_S2:{}/backgrounds_23_B_TOTY26_{}_STATIC"  # last year's real design
# key: title, first caption line, cards, ATB voice lines. Same three names never twice in a row
CONCEPTS = {
    "C_ATT": ("TOTY 27 attack", "TOTY 27 attack concept. Which one breaks the game? 😳", [("Lamine Yamal", "RW"), ("Haaland", "ST"), ("Vini Jr.", "LW")], ("toty_coming", "toty_xi")),
    "C_MID": ("TOTY 27 midfield", "TOTY 27 midfield concept. Who runs the middle? 😮‍💨", [("Vitinha", "CM"), ("Bellingham", "CM"), ("Pedri", "CM")], ("toty_mid",)),
    "C_DEF": ("TOTY 27 defence", "TOTY 27 defence concept. Who gets past them? 🧱", [("Nuno Mendes", "LB"), ("van Dijk", "CB"), ("Saliba", "CB")], ("toty_def",)),
    "C_RW": ("TOTY 27 right wing", "Messi, Yamal or Raphinha with a TOTY 27 card? 🤯", [("Raphinha", "RW"), ("Messi", "RW"), ("Lamine Yamal", "RW")], ("toty_wing",)),
    "C_ICON": ("TOTY 27 Icons", "TOTY 27 Icons concept. Which legend do you want? 👑", [("Ronaldinho", "LW"), ("Zidane", "CAM"), ("Ronaldo", "ST")], ("toty_coming", "toty_xi")),
    "C_MADRID": ("TOTY Real Madrid", "Three Real Madrid stars with TOTY 27 cards 🤍", [("Mbappé", "ST"), ("Bellingham", "CM"), ("Courtois", "GK")], ("toty_xi", "toty_coming")),
    "C_GK": ("TOTY 27 keepers", "TOTY 27 goalkeeper concept. Can anyone score? 🧤", [("Courtois", "GK"), ("Unai Simón", "GK"), ("Kobel", "GK")], ("toty_predict",)),
    "C_BARCA": ("TOTY Barcelona", "Three Barcelona stars with TOTY 27 cards 💙❤️", [("Pedri", "CM"), ("Lamine Yamal", "RW"), ("Raphinha", "RW")], ("toty_xi", "toty_coming")),
    "C_PSG": ("TOTY PSG", "Three PSG stars with TOTY 27 cards 🔥", [("Kvaratskhelia", "LW"), ("Vitinha", "CM"), ("Nuno Mendes", "LB")], ("toty_coming", "toty_xi")),
    "C_CDM": ("TOTY 27 CDM", "TOTY 27 CDM concept. Rice, Rodri or Kimmich? 🛡️", [("Rice", "CDM"), ("Rodri", "CDM"), ("Kimmich", "CDM")], ("toty_mid",)),
    "C_LW": ("TOTY 27 left wing", "TOTY 27 left wing concept. Who is the fastest? ⚡", [("Barcola", "LW"), ("Vini Jr.", "LW"), ("Kvaratskhelia", "LW")], ("toty_wing",)),
    "C_FRANCE": ("TOTY France", "Three French stars with TOTY 27 cards 🇫🇷", [("Barcola", "LW"), ("Mbappé", "ST"), ("Saliba", "CB")], ("toty_xi", "toty_coming")),
    "C_ST": ("TOTY 27 strikers", "TOTY 27 striker concept. One spot, who gets it? 😤", [("Kane", "ST"), ("Mbappé", "ST"), ("Haaland", "ST")], ("toty_st", "toty_pick")),
    "C_ICON2": ("TOTY 27 Icons", "Three more legends with TOTY 27 cards 👑", [("Cruyff", "CAM"), ("Maldini", "CB"), ("Henry", "ST")], ("toty_coming", "toty_xi")),
    "C_BACK": ("TOTY 27 defence", "TOTY 27 wall concept. Would you even attack this? 🧱", [("Cucurella", "LB"), ("Pacho", "CB"), ("van Dijk", "CB")], ("toty_def",)),
    "C_ENGLAND": ("TOTY England", "Three England stars with TOTY 27 cards 🏴", [("Bellingham", "CM"), ("Kane", "ST"), ("Rice", "CDM")], ("toty_xi", "toty_coming")),
    "C_ATT2": ("TOTY 27 attack", "One TOTY 27 attacker for your team. Who? 🤔", [("Messi", "RW"), ("Mbappé", "ST"), ("Kvaratskhelia", "LW")], ("toty_coming", "toty_xi")),
    "C_MID2": ("TOTY 27 midfield", "TOTY 27 midfield, part 2. Pick your engine 🔋", [("Rodri", "CDM"), ("Pedri", "CM"), ("Vitinha", "CM")], ("toty_mid",)),
    "C_LAST": ("TOTY 27 dream", "The TOTY 27 card you want the most? 😳", [("Haaland", "ST"), ("Lamine Yamal", "RW"), ("van Dijk", "CB")], ("toty_coming", "toty_xi")),
}
# key: title, first caption line, cards (name, position), ATB voice lines
VOTES = {
    "ST": ("TOTY striker?", "Only one striker makes the Team of the Year 😳", [("Haaland", "ST"), ("Kane", "ST"), ("Mbappé", "ST")], ("toty_st", "toty_pick")),
    "RW": ("TOTY right wing?", "Yamal, Raphinha or Messi for Team of the Year? 🤯", [("Lamine Yamal", "RW"), ("Raphinha", "RW"), ("Messi", "RW")], ("toty_wing",)),
    "LW": ("TOTY left wing?", "Who gets the Team of the Year left wing? 🤔", [("Vini Jr.", "LW"), ("Kvaratskhelia", "LW"), ("Barcola", "LW")], ("toty_wing",)),
    "CM": ("TOTY midfielder?", "One midfielder, three monsters 😮‍💨", [("Vitinha", "CM"), ("Bellingham", "CM"), ("Pedri", "CM")], ("toty_mid",)),
    "CDM": ("TOTY CDM?", "Rodri, Rice or Kimmich for Team of the Year? 🛡️", [("Rodri", "CDM"), ("Rice", "CDM"), ("Kimmich", "CDM")], ("toty_mid",)),
    "CB": ("TOTY defender?", "Which centre back makes Team of the Year? 🧱", [("van Dijk", "CB"), ("Saliba", "CB"), ("Pacho", "CB")], ("toty_def",)),
    "LB": ("TOTY left back?", "The left back vote is harder than you think 😬", [("Nuno Mendes", "LB"), ("Cucurella", "LB"), ("Dimarco", "LB")], ("toty_def",)),
    "GK": ("TOTY goalkeeper?", "Who is the best goalkeeper of the year? 🧤", [("Unai Simón", "GK"), ("Courtois", "GK"), ("Kobel", "GK")], ("toty_predict",)),
    "SNUB": ("Not nominated!", "These three are not even on the TOTY list 😳", [("Hakimi", "RB"), ("Valverde", "RB"), ("Neymar Jr", "LW")], ("toty_snub",)),
}


def due(slot):
    """This dated slot's TOTY post, or None. Concepts stop as soon as real TOTY 27 cards are in the game."""
    key = PLAN.get(slot)
    if key in CONCEPTS:
        from fmm import cardstats
        cards = json.loads(cardstats.CACHE.read_text(encoding="utf-8"))["cards"] if cardstats.CACHE.exists() else []
        if any("TOTY27" in (c.get("program") or "") for c in cards):
            return None
    return key


def concept_card(cards, name, pos, icon):
    """The player's own render on last year's official TOTY background, stamped FMM CONCEPT. Made once, kept in git
    (so the cloud never picks another picture)."""
    import io
    from PIL import Image
    from PIL import ImageDraw
    from fmm import fmf, renderz, slots
    from fmm.brand import title_font
    out = slots.ROOT / "assets" / "toty_concept" / f"{name.replace(' ', '')}_{pos}.webp"
    if not out.exists():
        out.parent.mkdir(parents=True, exist_ok=True)
        for c in sorted((c for c in cards if c["name"] == name and c.get("img_player")), key=lambda c: (c["pos"] != pos, -c["ovr"])):
            a = Image.open(io.BytesIO(renderz.fetch(c["img_player"]))).convert("RGBA").getchannel("A")
            if sum(a.histogram()[128:]) > a.width * a.height * .05:  # some Icons have an empty player picture (drawn in the card)
                break
        else:
            raise RuntimeError(f"no player picture for {name}")
        bg = BG.format(589, "ICON") if icon else BG.format(224, "LIVE")
        col = dict.fromkeys(("rating", "position", "name"), "#0A1C5C") if icon else {}  # the Icon design is white
        img = fmf.build_card({**c, "ovr": OVR, "pos": pos, "img_bg": bg, "layout": {}, "colors": col}, size=700).convert("RGBA")
        d, f, s = ImageDraw.Draw(img), title_font(int(img.width * .06)), "FMM CONCEPT"
        w, y = d.textlength(s, font=f), int(img.height * .80)
        d.rounded_rectangle(((img.width - w) / 2 - 14, y - 6, (img.width + w) / 2 + 14, y + f.size + 10), 12, fill=(0, 0, 0, 215))
        d.text((img.width / 2, y), s, font=f, fill=(255, 215, 0), anchor="ma")
        img.save(out, quality=94, method=6)
    return str(out)


def build_concept(key):
    from fmm import cardstats, slots
    title, hook, want, voice = CONCEPTS[key]
    cards = list(slots.confirmed_only({c["id"]: c for c in cardstats.load()}).values())
    three = [max((c for c in cards if c["name"] == n), key=lambda c: c["ovr"]) for n, _ in want]
    atb.VOICE["choose"] = atb._F(*voice)
    post = {"id": "slot", "type": "pick3", "big": True, "title": title, "subtitle": "FMM concept cards, not official",
            "cards": [concept_card(cards, n, p, key.startswith("C_ICON")) for n, p in want], "names": [c["name"] for c in three]}
    caption = (f"{hook}\n\n" + "\n".join(f"{e} {OVR} {p} {slots.SAY.get(n, n)}" for e, (n, p) in zip("❤️ 😮 😆".split(), want))
               + f"\n\nFMM concept cards on last year's design. {OVR} OVR is what creators expect, EA has not confirmed it.\n\n"
               "React with the one you want 👇\n\n#TOTY27 #FCMobile #FCMobile27 #EAFC27 #FMM")
    return post, caption


def build(key):
    if key in CONCEPTS:
        return build_concept(key)
    return build_vote(key)


def build_vote(key):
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
               + f"\n\n{ask}\n\n#TOTY27 #FCMobile #FCMobile27 #EAFC27 #FMM")
    return post, caption


if __name__ == "__main__":  # check: every planned vote has 3 confirmed cards and its voice clip
    for k in [*VOTES, *CONCEPTS]:
        p, _ = build(k)
        assert len(p["cards"]) == 3 and all(c.exists() for c in atb.VOICE["choose"]), k
    assert set(PLAN.values()) <= {*VOTES, *CONCEPTS}
    print("toty: ok")
