"""The coming 7 days, slot by slot, for the owner to check (Google Doc via GOOGLE_TRIGGER.gs, and content/week_plan.md).

Made on Thursdays after the new cards land. A plan, not a promise: each post is still built ~1 h before its slot,
so new cards, codes, Drive clips and confirmed events can change it.
    python -m fmm.weekplan      -> write content/week_plan.md now
"""
import copy, datetime as dt, types
from pathlib import Path

from fmm import slots

OUT = Path(__file__).resolve().parent.parent / "content" / "week_plan.md"
XI = {"attack": "Budget XI part 1/3: attack", "defence": "Budget XI part 2/3: defence",
      "midfield": "Budget XI part 3/3: midfield", "xi": "Best Cheap Beast H2H Lineup (full XI + shard prices)", "all": "Budget XI: all 4 (swipe post)"}


def plan(start=None, days=None):
    start = start or dt.date.today()
    days = days or ((3 - start.weekday()) % 7 or 7) + 1  # owner's "BU": today until next Thursday
    fresh, db, _ = slots.latest_players()
    st = copy.deepcopy(slots.load_state())  # dry run: nothing is saved
    lines = [f"# FMM plan: {start:%a %d %b} to {start + dt.timedelta(days=days - 1):%a %d %b %Y}", "",
             "Times are Bangladesh time. Top 10, Back Four, Best Attack, Best XI and Shard Guide post as photo + Reel; Choose 1, Versus and Budget XI as Reel only.", ""]
    from fmm import ready
    real_dt = slots.dt
    try:
        for i in range(days):
            day = start + dt.timedelta(days=i)
            # make slots.pick see this day
            slots.dt = types.SimpleNamespace(
                date=type("D", (dt.date,), {"today": classmethod(lambda c, d=day: d)}),
                datetime=type("T", (dt.datetime,), {"now": classmethod(lambda c, tz=None, d=day: dt.datetime(d.year, d.month, d.day, 12, tzinfo=tz))}),
                timedelta=dt.timedelta, UTC=dt.UTC)
            lines += [f"## {day:%A %d %b}", "", "| Time | Post |", "|---|---|"]
            lines += ["| 01:00 | Stop game (UK / Europe evening) |", "| 04:00 | Brazilian stop game (Brazil evening) |"]
            for slot in sorted(slots.SLOTS):
                slots._SLOT["v"] = slot
                try:
                    ctype, players, _ = slots.pick(slots.SLOTS[slot], fresh, db, st)
                except Exception as ex:
                    ctype, players = f"(could not plan: {str(ex)[:40]})", []
                what = describe(ctype, players, st, day)
                clip = ready.REELS.get(f"{day:%Y-%m-%d}-{slot}")  # finished pack Short takes this slot
                if clip:
                    what = "Pack Short: " + clip[2].splitlines()[0]
                for p in players[:1] if ctype.startswith("review") else []:
                    st["featured"] += [str(p["id"]), f"{p['name']}|{p['ovr']}|{p['pos']}"]
                lines.append(f"| {slot[:2]}:{slot[2:]} | {what} |")
                if slot == "0700":
                    lines.append("| 10:00 | US stop game (New York night, LA evening) |")
                if slot == "1600" and f"{day:%Y-%m-%d}-2000" in ready.LONGS:
                    lines.append("| 20:00 | Long pack video (YouTube + Facebook) |")
                elif slot == "1600" and day.weekday() != 3:
                    lines.append("| 19:00 | Stop game (fills the gap, owner 29 Dec) |")
                if slot == "1600" and day.weekday() == 3:
                    lines.append("| 20:00 | Green-screen reveal of the new card |")
            lines.append("")
    finally:
        slots.dt = real_dt
    lines += ["Extras any day: new redeem codes, new-player drop (Thursday), stop games 1 AM (UK / Europe), 4 AM (Brazil), 10 AM (US).", ""]
    OUT.write_text("\n".join(lines), encoding="utf-8")
    return "\n".join(lines)


def describe(ctype, players, st, day):
    p = players[0] if players else {}
    if ctype == "formation":
        from fmm import formation
        return "Formation Reel: " + formation.MODES[formation.PLAN[f"{day.isoformat()}-{slots.slot_now()}"]][0].title()
    if ctype == "cardwall":
        from fmm import cardwall
        return "Card wall Reel: " + cardwall.THEMES[cardwall.PLAN[f"{day.isoformat()}-{slots.slot_now()}"]][0].title()
    if ctype in ("prime", "real"):
        return "Prime legend edit Reel" if ctype == "prime" else "Card vs real life Reel (3 legends)"
    if ctype == "legendvs":
        return "Legend duel: who was the best ever?"
    if ctype in ("review_reel", "review_post"):
        return f"Review {'Reel' if ctype == 'review_reel' else 'photo'}: {p.get('ovr')} {p.get('pos')} {p.get('name')}"
    if ctype == "xi":
        f = str(st.get("force", {}).get(f"{day.isoformat()}-1300") or "")
        step = f.split(":", 1)[1] if ":" in f else {2: "xi", 3: "attack", 4: "defence", 5: "midfield", 6: "xi"}.get(day.weekday(), "all")
        return XI.get(step, "Budget XI")
    if ctype == "statrank":
        s, pos = slots.series_today()
        return f"Top 10 {pos.replace('ALL ', 'all of ')} by {slots.STAT_NAME[s]}"
    if ctype == "podium":
        return "Top 3 " + ["ST", "CB", "CAM", "LW", "GK", "CDM", "RW", "CM", "LB", "RB"][day.toordinal() % 10] + " podium"
    if ctype == "choose":
        from fmm import toty
        k = toty.due(f"{day.isoformat()}-{slots.slot_now()}")
        if k:
            v = toty.VOTES.get(k) or toty.CONCEPTS[k]
            return f"TOTY {'vote' if k in toty.VOTES else '27 concept'}: {v[0]} " + " / ".join(n for n, _ in v[2])
        g = [["CB", "LB", "RB"], ["ST", "LW", "RW"], ["CM", "CAM", "CDM"]][day.toordinal() % 3]
        return f"Choose 1: three 122+ {g[(day.toordinal() // 3) % 3]} cards"
    if ctype == "versus":
        return "Stats battle: " + " vs ".join(f"{x.get('ovr')} {x.get('name')}" for x in players[:2])
    return {"countdown": "Countdown Reel: this week's best new cards", "tierlist": "Tier list Reel: this week's cards",
            "rank10": "Top 10 ranking", "pick3": "Pick one (3 cards)", "guess": "Guess the player", "compare4": "Top 4 stats table",
            "rate": "Rate the card", "goat": "CR7 vs Messi stats battle", "gem": "Hidden gem", "worth": "Is the event worth it?", "meme": "Meme",
            "statxi": "Best XI by a stat on the pitch (weekly stat: PAC/DRI/SHO/PHY/DEF/PAS)",
            "vs": "Numbered VS Reel: two stars, five stat rounds",
            "legends": "Legends vs Legends: who wins? (two famous trios)",
            "frontthree": "Build your front three (9 attackers with shard prices + budget)",
            "backfour": "Build your back four (12 defenders with shard prices + budget)",
            "attacks": "Which one is the best attack? (3 famous trios as FC Mobile cards)",
            "shardguide": "Shard Guide carousel: cheap beasts under 5,000 shards" if day.weekday() == 6 else "Shard Guide carousel (Must claim / Worth the shards / Worth but wait)",
            "stopgame": "Stop game Reel: 'Can you stop on ...?' (this week's new card, else a star)",
            "skip": "Stop game Reel: 'Can you stop on ...?'"}.get(ctype, ctype)


if __name__ == "__main__":
    print(plan())
