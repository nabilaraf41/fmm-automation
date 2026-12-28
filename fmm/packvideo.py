"""Draft / pack opening videos from the owner's screen recording (owner 28 Dec: Shorts AND long, ATB says the goal first, then reacts).
python -m fmm.packvideo short|long  -> output/pack100/<name>.mp4   (PC only: needs the recording and the Flow clips)
New recording: change SRC, PULLS, SHORT, LONG below (times studied frame by frame)."""
import subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image, ImageDraw, ImageEnhance
from fmm.brand import font, load_card
from fmm.thumb import big_text

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "output" / "pack100"
CL = ROOT / "assets" / "flow_new" / "pack28"
RZ = ROOT / "assets" / "cards" / "rz"
SRC = OUT / "own30.mp4"  # 2082x982; the 120 fps original as a 30 fps copy (ffmpeg -vf fps=30 -crf 14 -g 15), else every cut takes minutes
MUSIC = ROOT / "assets" / "music" / "Racecar - The Grey Room _ Density & Time.mp3"
CARD = {"B": RZ / "f30925134.png", "G": RZ / "f24056308.png", "H": RZ / "f30925138.png"}
PULLS = "BGGBGG"                                        # in the order they came: draft 20, 40, 60, 90, 90, 100
CROP = {"menu": (400, 130, 980, 526), "mid": (127, 0, 1828, 982), "cards": (232, 92, 620, 333), "top": (232, 118, 480, 258), "page": (60, 30, 1000, 537)}  # x y w h, all 1.862:1
Y, W_, R = (255, 225, 0), (255, 255, 255), (255, 60, 60)
# src start, src end, speed, crop, ATB clip, clip start, voice, drafts opened, pulls shown, length (last frame holds), captions
SHORT = [
    (1.0, 5.0, 1, "menu", "need", 2.55, 1, 0, 0, 4.1, [("I HAVE 100 DRAFTS", 0, 2.1), ("AND I NEED HYYPIÄ!", 2.1, 4.1)]),
    (10.0, 11.0, 1.5, "mid", "last", 0.0, 0, 10, 0, 0, []), (11.4, 12.9, 1.4, "cards", "last", 0.7, 0, 10, 0, 0, []),
    (19.8, 21.9, 1.3, "mid", "two", 0.0, 0, 20, 0, 0, []), (22.4, 24.6, 1, "top", "baines", 4.25, 1, 20, 1, 0, [("BAINES 123! LET'S GO!", 0, 2.2)]),
    (31.7, 32.4, 1.4, "mid", "last", 0.0, 0, 30, 1, 0, []), (32.95, 34.1, 1.2, "cards", "last", 0.5, 0, 30, 1, 0, []),
    (40.0, 42.2, 1.4, "mid", "last", 0.6, 0, 40, 1, 0, []), (44.45, 45.1, .7, "page", "need", 1.3, 0, 40, 2, 0, []),
    (51.2, 51.8, 1.2, "mid", "degea", 0.0, 0, 50, 2, 0, []), (51.95, 52.5, 1, "cards", "nothing", 2.6, 1, 50, 2, 3.1, [("NOTHING...", 0, 1.3), ("ABSOLUTELY NOTHING!", 1.3, 3.1)]),
    (56.2, 56.75, 1, "mid", "degea", 1.0, 0, 60, 2, 0, []), (58.95, 59.6, .65, "page", "degea", 1.6, 0, 60, 3, 0, []),
    (66.4, 67.1, 1, "cards", "last", 0.0, 0, 70, 3, 0, []), (71.95, 72.7, 1, "cards", "last", 0.7, 0, 80, 3, 0, []),
    (76.5, 77.5, 1.2, "mid", "two", 0.3, 0, 90, 3, 0, []), (77.9, 79.2, 1, "cards", "two", 1.35, 1, 90, 5, 1.35, [("NO WAY!", 0, 2)]), (81.5, 82.7, 1, "page", "two", 2.7, 1, 90, 5, 2.25, [("TWO BIG ONES IN ONE PACK!", 0, 3)]),
    (90.0, 90.85, 1.2, "mid", "degea", 2.4, 0, 100, 5, 0, []), (91.5, 92.2, 1, "top", "degea", 4.05, 1, 100, 6, 1.75, [("DE GEA AGAIN?", 0, 2)]), (93.0, 94.0, 1, "page", "degea", 5.8, 1, 100, 6, 1.65, [("BRO, SERIOUSLY?", 0, 2)]),
    (96.6, 100.2, 1, "mid", "last", 2.6, 1, 100, 6, 0, [("LAST 10 DRAFTS...", 0, 2.0), ("COME ON, PLEASE!", 2.0, 3.6)]), (100.95, 102.0, 1, "cards", "need", .8, 0, 110, 6, 0, []),
    (103.0, 106.5, 1, "menu", "end", 1.95, 1, 110, 6, 4.1, [("110 DRAFTS", 0, 1.8), ("AND NO HYYPIÄ!", 1.8, 4.1)]),
]
A, B = 5.4, 102.3                                       # recording kept whole in the long video
LONG = [(22.4, "baines", 4.25, 6.4, ["BAINES 123! LET'S GO!"]), (52.0, "nothing", 2.6, 5.8, ["NOTHING...", "ABSOLUTELY NOTHING!"]),
        (77.95, "two", 1.35, 5.0, ["NO WAY!", "TWO BIG ONES IN ONE PACK!"]), (91.5, "degea", 4.05, 7.5, ["DE GEA AGAIN?", "BRO, SERIOUSLY?"]),
        (96.3, "last", 2.6, 6.2, ["LAST 10 DRAFTS...", "COME ON, PLEASE!"])]
COUNT = [(A, 0, 0), (11.4, 10, 0), (22.4, 20, 1), (32.95, 30, 1), (42.9, 40, 2), (51.95, 50, 2), (56.9, 60, 3), (66.3, 70, 3),
         (71.9, 80, 3), (77.9, 90, 5), (91.4, 100, 6), (100.95, 110, 6)]
X264 = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2"]
VOX = "highpass=f=80,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,volume=1.1,alimiter=limit=0.9"


def ff(*a):
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, a)], capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(r.stderr[-600:])


def plate(s, size, fill, max_w):
    t = big_text(s, size, fill, stroke=11, max_w=max_w)
    return t


def slots(img, x, y, h, got, step):
    """Best pulls fill up, the wanted card stays grey: viewers wait for the last slot."""
    d = ImageDraw.Draw(img)
    for i in range(len(PULLS) + 1):
        want = i == len(PULLS)
        c = load_card(CARD["H" if want else PULLS[i]]); c = c.resize((int(c.width * h / c.height), h), Image.LANCZOS)
        if want:
            g = ImageEnhance.Brightness(c.convert("LA").convert("RGBA")).enhance(.55); g.putalpha(c.getchannel("A")); c = g
            d.rounded_rectangle((x + i * step - 4, y - 4, x + i * step + c.width + 4, y + h + 4), 14, outline=R, width=5)
        elif i >= got:
            d.rounded_rectangle((x + i * step + 6, y + 6, x + i * step + c.width - 6, y + h - 6), 12, fill=(0, 0, 0, 120), outline=(255, 255, 255, 110), width=3)
            continue
        img.alpha_composite(c, (x + i * step, y))
        if want:
            d.text((x + i * step + c.width / 2, y + h / 2), "?", font=font("Anton-Regular.ttf", int(h * .7)), fill=Y, anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0))


def short_seg(k):
    a, b, sp, crop, clip, cs, voice, n, got, dur, caps = SHORT[k]
    dur = dur or (b - a) / sp
    img = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.rectangle((0, 620, 1080, 870), fill=(8, 10, 24)); d.rectangle((0, 620, 1080, 626), fill=Y); d.rectangle((0, 866, 1080, 872), fill=Y)
    f = font("Anton-Regular.ttf", 66)
    last = n == 110
    d.text((30, 680), "NO HYYPIÄ" if k == len(SHORT) - 1 else "100 DRAFTS FOR HYYPIÄ", font=f, fill=R if k == len(SHORT) - 1 else W_, anchor="lm")
    d.text((1050, 680), f"{n}/100" if not last else "110!", font=font("Anton-Regular.ttf", 84), fill=Y, anchor="rm")
    slots(img, 24, 737, 124, got, 150)
    p = OUT / f"s{k:02d}.png"; img.save(p)
    caps_in, vf = [], ""
    for j, (s, t0, t1) in enumerate(caps):
        c = plate(s, 104, Y if j == len(caps) - 1 else W_, 1000); q = OUT / f"s{k:02d}_{j}.png"; c.save(q); caps_in += ["-i", q]
        vf += f";[v{j}][{3 + j}:v]overlay=(W-w)/2:{600 - c.height}:enable='between(t,{t0},{t1})'[v{j + 1}]"
    x, y, w, h = CROP[crop]
    ff("-ss", a, "-t", b - a, "-i", SRC, "-ss", cs, "-i", CL / f"{clip}.mp4", "-i", p, *caps_in, "-filter_complex",
       f"[0:v]setpts=(PTS-STARTPTS)/{sp},fps=30,tpad=stop_mode=clone:stop_duration=6,split[r1][r2];"
       f"[r1]scale=-2:240,crop=135:240,boxblur=5:2,scale=1080:1920,eq=brightness=-0.2,setsar=1[bg];[r2]crop={w}:{h}:{x}:{y},scale=1080:580:flags=lanczos,eq=saturation=1.12:contrast=1.04[g];"
       f"[1:v]setpts=PTS-STARTPTS,fps=30,scale=1138:640,crop=1080:620:29:0,tpad=stop_mode=clone:stop_duration=6[t];"
       f"[bg][g]overlay=0:870[b1];[b1][t]overlay=0:0[b2];[b2][2:v]overlay=0:0[v0]{vf};"
       f"[0:a]asetpts=PTS-STARTPTS,atempo={sp},volume=0.55,apad[ga];[1:a]asetpts=PTS-STARTPTS,{VOX},volume={voice},apad[va];[ga][va]amix=inputs=2:normalize=0[a]",
       "-map", f"[v{len(caps)}]", "-map", "[a]", "-t", f"{dur:.3f}", "-threads", 3, *X264, OUT / f"s{k:02d}.mp4")
    return dur


def join(parts, out, sfx, video=("-c:v", "copy")):
    lst = OUT / f"{out.stem}.txt"; lst.write_text("".join(f"file '{p.as_posix()}'\n" for p in parts))
    S = ROOT / "assets" / "sfx"; ins, fl, names = [], "", ""
    for i, (nm, t) in enumerate(sfx):
        ins += ["-i", S / f"{nm}.wav"]; fl += f"[{i + 2}:a]aresample=48000,adelay={int(t * 1000)}:all=1,volume=0.35[x{i}];"; names += f"[x{i}]"
    ff("-f", "concat", "-safe", 0, "-i", lst, "-stream_loop", -1, "-ss", 15, "-i", MUSIC, *ins, "-filter_complex",
       f"[1:a]loudnorm=I=-31:TP=-6,aresample=48000[m];{fl}[0:a][m]{names}amix=inputs={2 + len(sfx)}:normalize=0:duration=first,loudnorm=I=-15:TP=-2,aresample=48000[a]",
       "-map", "0:v", "-map", "[a]", *video, "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out)


def short():
    with ThreadPoolExecutor(3) as ex:
        durs = list(ex.map(short_seg, range(len(SHORT))))
    t, fx = 0, []
    for s, d_ in zip(SHORT, durs):
        if s[3] in ("cards", "top", "page"):
            fx.append(("impact" if s[6] and s[8] else "pop", t))
        t += d_
    fx.append(("stamp", t - durs[-1] + 1.8))
    join([OUT / f"s{k:02d}.mp4" for k in range(len(SHORT))], OUT / "draft_short.mp4", fx)
    print("short", round(t, 1), "s")


def full(clip, a, b, caps, out):
    """ATB full screen with big captions (long video: first and last seconds)."""
    ins, vf, n = [], "[0:v]setpts=PTS-STARTPTS,fps=30,scale=1920:1080:flags=lanczos,setsar=1[v0]", len(caps)
    for j, s in enumerate(caps):
        c = plate(s, 170, Y if j == n - 1 else W_, 1500); q = OUT / f"{out.stem}_{j}.png"; c.save(q); ins += ["-i", q]
        vf += f";[v{j}][{j + 1}:v]overlay=(W-w)/2:H-h-40:enable='between(t,{(b - a) * .47 * j},{(b - a) * (.47 if j < n - 1 else 1)})'[v{j + 1}]"
    ff("-ss", a, "-t", b - a, "-i", CL / f"{clip}.mp4", *ins, "-filter_complex", vf + f";[0:a]{VOX}[a]", "-map", f"[v{n}]", "-map", "[a]", "-threads", 3, *X264, out)


def long_main():
    """The recording at normal speed, ATB facecam bottom-left, counter + best pulls under it."""
    ff("-t", 2.5, "-i", CL / "last.mp4", "-an", "-vf", "fps=30,scale=480:270,split[a][b];[b]reverse[r];[a][r]concat=n=2", *X264[:8], OUT / "idle.mp4")
    ins = ["-ss", A, "-t", B - A, "-i", SRC, "-stream_loop", -1, "-t", B - A, "-i", OUT / "idle.mp4"]
    vf = ("[0:v]setpts=PTS-STARTPTS,fps=30,scale=1920:905:flags=lanczos,eq=saturation=1.12:contrast=1.04,pad=1920:1080:0:0:0x080A18,setsar=1[g];"
          "[1:v]pad=492:282:6:6:0xFFE100[c0];[g][c0]overlay=20:610[v0]")
    af, mix, i, v = "[0:a]volume=0.6[ga]", "[ga]", 2, 0
    for t, clip, a, b, caps in LONG:
        T, D = t - A, b - a
        ins += ["-ss", a, "-t", D, "-i", CL / f"{clip}.mp4"]
        vf += f";[{i}:v]setpts=PTS-STARTPTS+{T}/TB,fps=30,scale=720:405,pad=732:417:6:6:0xFFE100[c{i}];[v{v}][c{i}]overlay=20:475:enable='between(t,{T},{T + D})':eof_action=pass[v{v + 1}]"
        af += f";[{i}:a]asetpts=PTS-STARTPTS,{VOX},aresample=48000,adelay={int(T * 1000)}:all=1[a{i}]"; mix += f"[a{i}]"; i += 1; v += 1
        for j, s in enumerate(caps):
            c = plate(s, 110, Y if j == len(caps) - 1 else W_, 1080); q = OUT / f"l{i}_{j}.png"; c.save(q); ins += ["-i", q]
            cut = [T, T + D * .45, T + D] if len(caps) > 1 else [T, T + D]
            vf += f";[v{v}][{i}:v]overlay=1330-w/2:640:enable='between(t,{cut[j]},{cut[j + 1]})'[v{v + 1}]"; i += 1; v += 1
    for j, (t, n, got) in enumerate(COUNT):
        img = Image.new("RGBA", (1920, 175), (8, 10, 24, 255)); d = ImageDraw.Draw(img); d.rectangle((0, 0, 1920, 6), fill=Y)
        d.text((40, 92), "DRAFTS OPENED", font=font("Anton-Regular.ttf", 56), fill=W_, anchor="lm")
        d.text((400, 90), f"{n}/100" if n < 110 else "110 (+10)", font=font("Anton-Regular.ttf", 96), fill=Y, anchor="lm")
        d.text((800, 92), "BEST PULLS", font=font("Anton-Regular.ttf", 48), fill=W_, anchor="lm")
        slots(img, 1030, 22, 138, got, 126)
        q = OUT / f"bar{j}.png"; img.save(q); ins += ["-i", q]
        e = COUNT[j + 1][0] - A if j + 1 < len(COUNT) else 999
        vf += f";[v{v}][{i}:v]overlay=0:905:enable='gte(t,{t - A})*lt(t,{e})'[v{v + 1}]"; i += 1; v += 1
    n = mix.count("[")
    ff(*ins, "-filter_complex", vf + ";" + af + f";{mix}amix=inputs={n}:normalize=0:duration=first[a]", "-map", f"[v{v}]", "-map", "[a]", "-t", B - A, *X264, OUT / "l1.mp4")


def long():
    with ThreadPoolExecutor(2) as ex:
        jobs = [ex.submit(long_main), ex.submit(full, "need", 2.4, 6.75, ["I HAVE 100 DRAFTS", "AND I NEED HYYPIÄ!"], OUT / "l0.mp4"),
                ex.submit(full, "end", 1.9, 6.2, ["110 DRAFTS", "AND NO HYYPIÄ!"], OUT / "l2.mp4")]
        [j.result() for j in jobs]
    off = 4.35 - A
    fx = [("impact" if g > (COUNT[i - 1][2] if i else 0) else "pop", t + off) for i, (t, n, g) in enumerate(COUNT) if n]
    join([OUT / f"l{k}.mp4" for k in range(3)], OUT / "draft_long.mp4", fx,  # one uniform encode: the parts have different colour tags
         ["-vf", "scale=1920:1080:out_color_matrix=bt709:out_range=tv,setsar=1,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
          "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709"])
    print("long ok")


if __name__ == "__main__":
    {"short": short, "long": long}[sys.argv[1]]()
