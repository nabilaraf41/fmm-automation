"""Card wall Reel (views study 2 Jan 2027): 12 big cards across the full width, shard price under each, all visible on
frame 1, ATB moving below, 7 seconds. Shape of the card lists that win on JonfQ / Fc insider; ours were small pictures.
One-week test against the stat Top 10: PLAN = {date-slot: theme}. Prices: FC Mobile Forum (fmm.shards).

    python -m fmm.cardwall GK outdir     -> build one sample (never posts)
"""
import json, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw

from fmm import edits, motion, slots
from fmm.edits import txt
from fmm.motion import GOLD, RH, RW, WHITE, background, paste_center

PLAN = {}  # filled after the owner's yes
SPLIT, SECS, COLS, N = 1130, 7, 4, 12   # y where ATB's clip starts

# theme: big title, small line, first caption line, filter(card), sort key
_hi = lambda c: (-c["score"], c["shards"])
_ps = lambda *w: (lambda c: any(x in s.upper().replace(" ", "_") for s in c["ps"] for x in w))
THEMES = {
    "GK": ("TOP GOALKEEPERS", "WITH SHARD PRICES", "Top goalkeepers in FC Mobile with shard prices 🧤", lambda c: c["pos"] == "GK", _hi),
    "ST": ("STRIKERS UNDER 30K", "STAR SHARDS", "Best strikers under 30,000 Star Shards ⚽💎", lambda c: c["pos"] == "ST" and c["shards"] <= 30000, _hi),
    "CB": ("CENTRE BACKS UNDER 30K", "STAR SHARDS", "Best centre backs under 30,000 Star Shards 🛡️💎", lambda c: c["pos"] == "CB" and c["shards"] <= 30000, _hi),
    "FINESSE": ("FINESSE BEASTS", "FINESSE SHOT PLAYSTYLE", "Finesse Shot beasts in FC Mobile 🎯🔥", _ps("FINESSE"), _hi),
    "TRICKSTER": ("TRICKSTER BEASTS", "TRICKSTER PLAYSTYLE", "Trickster PlayStyle beasts in FC Mobile 🪄🔥", _ps("TRICKSTER"), _hi),
    "CHEAP": ("CHEAP BEASTS", "ALL UNDER 5,000 SHARDS", "Cheap beasts under 5,000 Star Shards 🤯💎", lambda c: c["shards"] < 5000, _hi),
    "124": ("CHEAPEST 124 CARDS", "STAR SHARD PRICES", "The cheapest 124 OVR cards right now 🤯💎", lambda c: c["ovr"] == 124, lambda c: c["shards"]),
}


def pick(theme, cards):
    _, _, _, ok, key = THEMES[theme]
    out, seen = [], set()
    for c in sorted((c for c in cards if ok(c)), key=key):
        if c["name"] not in seen:
            seen.add(c["name"]); out.append(c)
    return out[:N]


def cards():
    """Priced cards with art + PlayStyles; a price far under its OVR's cheapest 10% is a site mistake (see shardguide)."""
    from fmm import formation, renderz, shards
    out = formation.budget_cards()
    db = json.loads(renderz.DB.read_text(encoding="utf-8"))["players"].values()
    ps = {(shards.norm(p["name"]), p["ovr"], p["pos"]): p["playstyles"] for p in db if p.get("name") and p.get("playstyles")}
    by = {}
    for c in out:
        c["ps"] = ps.get((shards.norm(c["name"]), c["ovr"], c["pos"]), [])
        by.setdefault(c["ovr"], []).append(c["shards"])
    floor = {o: .6 * sorted(v)[len(v) // 10] for o, v in by.items()}
    return [c for c in out if c["shards"] >= floor[c["ovr"]]]


def wall(title, sub, items, out):
    f = background("event").convert("RGBA")
    ImageDraw.Draw(f).rectangle((0, 0, RW, 240), fill=(8, 8, 12, 255))  # covers the corner logo, the title needs the width
    txt(f, title, 105, 130, WHITE, maxw=1020)
    txt(f, sub, 205, 56, GOLD)
    cw, rh, top = RW / COLS, 294, 244
    for i, c in enumerate(items):
        x, y = cw * (i % COLS + .5), top + rh * (i // COLS)
        paste_center(f, edits.load(edits.card(c), 196), x, y + 98)
        txt(f, c["name"].upper(), y + 213, 28, WHITE, x=x, maxw=int(cw - 24), stroke=4)
        txt(f, f"{c['shards']:,}", y + 256, 40, GOLD, x=x, maxw=int(cw - 20), stroke=5)
    f.convert("RGB").save(out)


def build(theme, outdir):
    from fmm import atb, music
    title, sub, hook = THEMES[theme][:3]
    got = pick(theme, cards())
    if len(got) < N:
        raise RuntimeError(f"card wall {theme}: only {len(got)} cards")
    outdir = Path(outdir); outdir.mkdir(parents=True, exist_ok=True)
    png, out = outdir / "wall.png", outdir / "slot.mp4"
    wall(title, sub, got, png)
    host = atb.voiced("cardwall")
    if not host:
        raise RuntimeError("no ATB clip: Reel not made")
    song, start = music.pick()
    h = RH - SPLIT
    bar = f"drawbox=0:0:{RW}:10:color=0xE11D2E:t=fill"
    fc = (f"[0:v]fps=30,format=yuv420p,scale=w='2*trunc(540*(1+0.02*(exp(-pow((t-1.5)/0.22,2))+exp(-pow((t-4.2)/0.22,2)))))':h=-2:eval=frame,"
          f"crop={RW}:{RH}:(iw-{RW})/2:0[w];"
          f"[1:v]scale={RW}:{h}:force_original_aspect_ratio=increase:flags=lanczos,crop={RW}:{h},fps=30,{bar}[t];"
          f"[w][t]overlay=0:{SPLIT},unsharp=5:5:0.5,format=yuv420p[v];[2:a]volume=0.3[m];"
          f"[3:a]atrim=0:{atb.secs(host)},asetpts=PTS-STARTPTS,apad[vo];[vo][m]amix=inputs=2:duration=longest:normalize=0[a]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", str(png), "-stream_loop", "-1", "-an", "-i", str(host),
                    "-ss", str(start), "-i", str(song), "-i", str(host), "-filter_complex", fc, "-map", "[v]", "-map", "[a]",
                    "-t", str(SECS), "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-c:a", "aac", "-b:a", "160k",
                    "-movflags", "+faststart", str(out)], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "2.5", "-i", str(out), "-frames:v", "1", "-q:v", "2",
                    str(outdir / "slot_cover.jpg")], check=True)
    png.unlink()
    names = ", ".join(c["name"] for c in got[:4])
    caption = (f"{hook} ({names})\n\n" + "\n".join(f"{c['name']} {c['ovr']} {c['pos']}: {c['shards']:,} shards" for c in got)
               + f"\n\nWho is in your squad? 👇\n\nPrices: FC Mobile Forum.\n\n{slots.TAGS}")
    return out, caption, got


if __name__ == "__main__":
    if len(sys.argv) > 2:
        m, c, _ = build(sys.argv[1], sys.argv[2])
        print(m, "\n", c)
    else:
        C = cards()
        assert set(PLAN.values()) <= set(THEMES)
        for t in THEMES:
            g = pick(t, C)
            print(t, len(g), [(c["name"], c["ovr"], c["shards"]) for c in g])
            assert len({c["name"] for c in g}) == len(g) == N, t
        print("cardwall: ok")
