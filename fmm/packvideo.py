"""Draft / pack opening videos from the owner's screen recording (owner 28 Dec: Shorts AND long, ATB says the goal first, then reacts).
python -m fmm.packvideo d|c|s|a clean, then short|long  -> OUT/draft_short.mp4 / draft_long.mp4   (PC only: needs the recording and the Flow clips)
New recording: add a block to fmm/packrec.py (times studied frame by frame)."""
import subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image, ImageDraw, ImageEnhance
from fmm import packrec
from fmm.brand import font, load_card
from fmm.thumb import big_text

ROOT = Path(__file__).resolve().parent.parent
CL = ROOT / "assets" / "flow_new" / "pack28"
RZ = ROOT / "assets" / "cards" / "rz"
LABEL = "DRAFTS OPENED"
SILENT = False                                              # recording without game sound: louder effects + music
BASE = 0                                                    # drafts opened before this recording ("all" keeps one counter)
MUSIC = ROOT / "assets" / "music" / "Racecar - The Grey Room _ Density & Time.mp3"
Y, W_, R = (255, 225, 0), (255, 255, 255), (255, 60, 60)
X264 = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2"]
UNIFORM = ["-vf", "scale=1920:1080:out_color_matrix=bt709:out_range=tv,setsar=1,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
          "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709"]
VOX = "highpass=f=80,acompressor=threshold=-20dB:ratio=4:attack=5:release=80,equalizer=f=3000:t=q:w=1:g=4,volume=1.7,alimiter=limit=0.95:level=0"


def cl(n):
    """ATB clip: the Flow set made for packs, else the big set (real shouts: p_044 LET'S GO, p_046 / 01_shocked NO WAY, p_042 ARE YOU KIDDING ME). Look at the frames first: p_047 has blurred sides."""
    return next(p for p in (d / f"{n}.mp4" for d in (CL, ROOT / "assets" / "atb_pack", ROOT / "assets" / "atb_clips")) if p.exists())


def use(k):
    """Load one recording's settings (OUT, SRC, CARD, PULLS, SHORT, LONG ...) into this module."""
    globals().update(packrec.REC[k])
    OUT.mkdir(parents=True, exist_ok=True)


def ff(*a):
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, a)], capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(r.stderr[-600:])


def mute_song():
    """The game's menu song (licensed, copyright claim risk) sits at -27..-34 dB, the pack animations at -15..-25: keep only those.
    RAW (30 fps copy) -> SRC (same picture, song muted). Run once per recording: python -m fmm.packvideo c clean"""
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(RAW), "-vn", "-ac", "2", "-ar", "48000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.int16).reshape(-1, 2).astype(np.float32); st = 12000
    lev = np.array([20 * np.log10(np.sqrt((a[i:i + st] ** 2).mean()) / 32768 + 1e-6) for i in range(0, len(a), st)])
    on = lev > -24.5
    g = np.zeros(len(a), np.float32)
    k = 0
    while k < len(on):
        if not on[k]:
            k += 1; continue
        e = k
        while on[e + 1:e + 6].any():                          # quieter gaps up to 1.25 s stay inside the same animation
            e += 1 + int(np.argmax(on[e + 1:e + 6]))
        if e > k:                                             # one loud quarter second alone = a beat of the song
            g[k * st:(e + 1) * st] = 1
        k = e + 1
    f = 2400
    g = np.convolve(g, np.ones(f, np.float32) / f, "same")[:len(a)]   # 50 ms fades, no clicks
    wav = OUT / "clean.s16"; wav.write_bytes((a * g[:, None]).astype(np.int16).tobytes())
    ff("-i", RAW, "-f", "s16le", "-ar", 48000, "-ac", 2, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", SRC)
    print("kept", round(float(g.mean()) * 100), "% of the sound")


def plate(s, size, fill, max_w):
    t = big_text(s, size, fill, stroke=11, max_w=max_w)
    return t


def slots(img, x, y, h, got, step):
    """Best pulls fill up, the wanted card stays grey: viewers wait for the last slot."""
    d = ImageDraw.Draw(img)
    for i in range(len(PULLS) + bool(WANT)):
        want = i == len(PULLS) and got <= i                 # got > len(PULLS): the wanted card came
        c = load_card(CARD[WANT if i == len(PULLS) else PULLS[i]]); c = c.resize((int(c.width * h / c.height), h), Image.LANCZOS)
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
    head, col = next((h, c) for upto, h, c in HEAD if k <= upto)
    d.text((30, 680), head, font=f, fill=col, anchor="lm")
    d.text((1050, 680), f"{n:,}" if not TOTAL else f"{n}/{TOTAL}" if n <= TOTAL else f"{n}!", font=font("Anton-Regular.ttf", 84), fill=Y, anchor="rm")
    if SUB:
        d.text((SUB[0], 800), SUB[1], font=font("Anton-Regular.ttf", SUB[2]), fill=Y, anchor="mm")
    slots(img, 24, 737, 124, got, 150)
    p = OUT / f"s{k:02d}.png"; img.save(p)
    caps_in, vf = [], ""
    for j, (s, t0, t1) in enumerate(caps):
        c = plate(s, 104, Y if j == len(caps) - 1 else W_, 1000); q = OUT / f"s{k:02d}_{j}.png"; c.save(q); caps_in += ["-i", q]
        vf += f";[v{j}][{3 + j}:v]overlay=(W-w)/2:{600 - c.height}:enable='between(t,{t0},{t1})'[v{j + 1}]"
    x, y, w, h = CROP[crop]
    ff("-ss", a, "-t", b - a, "-i", SRC, "-ss", cs, "-i", cl(clip), "-i", p, *caps_in, "-filter_complex",
       f"[0:v]setpts=(PTS-STARTPTS)/{sp},fps=30,tpad=stop_mode=clone:stop_duration=6,split[r1][r2];"
       f"[r1]scale=-2:240,crop=135:240,boxblur=5:2,scale=1080:1920,eq=brightness=-0.2,setsar=1[bg];[r2]crop={w}:{h}:{x}:{y},scale=1080:580:flags=lanczos,eq=saturation=1.12:contrast=1.04[g];"
       f"[1:v]setpts=PTS-STARTPTS,fps=30,scale=1138:640,crop=1080:620:29:0,tpad=stop_mode=clone:stop_duration=6[t];"
       f"[bg][g]overlay=0:870[b1];[b1][t]overlay=0:0[b2];[b2][2:v]overlay=0:0[v0]{vf};"
       f"[0:a]asetpts=PTS-STARTPTS,atempo={sp},volume={.3 if voice else .55},apad[ga];[1:a]asetpts=PTS-STARTPTS,{VOX},volume={voice},apad[va];[ga][va]amix=inputs=2:normalize=0[a]",
       "-map", f"[v{len(caps)}]", "-map", "[a]", "-t", f"{dur:.3f}", "-threads", 3, *X264, OUT / f"s{k:02d}.mp4")
    return dur


def join(parts, out, sfx, video=("-c:v", "copy")):
    lst = OUT / f"{out.stem}.txt"; lst.write_text("".join(f"file '{p.as_posix()}'\n" for p in parts))
    S = ROOT / "assets" / "sfx"; ins, fl, names = [], "", ""
    for i, (nm, t) in enumerate(sfx):
        ins += ["-i", S / f"{nm}.wav"]; fl += f"[{i + 2}:a]aresample=48000,adelay={int(t * 1000)}:all=1,volume={.9 if SILENT else .35}[x{i}];"; names += f"[x{i}]"
    ff("-f", "concat", "-safe", 0, "-i", lst, "-stream_loop", -1, "-ss", 15, "-i", MUSIC, *ins, "-filter_complex",
       f"[1:a]loudnorm=I={-25 if SILENT else -31}:TP=-6,aresample=48000[m];{fl}[0:a][m]{names}amix=inputs={2 + len(sfx)}:normalize=0:duration=first,loudnorm=I=-15:TP=-2,aresample=48000,alimiter=limit=0.8:level=0[a]",
       "-map", "0:v", "-map", "[a]", *video, "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out)


def short():
    with ThreadPoolExecutor(3) as ex:
        durs = list(ex.map(short_seg, range(len(SHORT))))
    t, fx = 0, []
    for s, d_ in zip(SHORT, durs):
        if s[3] in ("cards", "top", "page", "item") or s[8]:
            fx.append(("impact" if s[6] and s[8] else "pop", t))
        t += d_
    fx.append(("stamp", t - durs[-1] + STAMP))
    join([OUT / f"s{k:02d}.mp4" for k in range(len(SHORT))], OUT / "draft_short.mp4", fx)
    print("short", round(t, 1), "s")


def full(clip, a, b, caps, out):
    """ATB full screen with big captions (long video: first and last seconds)."""
    ins, vf, n = [], "[0:v]setpts=PTS-STARTPTS,fps=30,scale=1920:1080:flags=lanczos,setsar=1[v0]", len(caps)
    for j, s in enumerate(caps):
        c = plate(s, 170, Y if j == n - 1 else W_, 1500); q = out.with_name(f"{out.stem}_{j}.png"); c.save(q); ins += ["-i", q]
        vf += f";[v{j}][{j + 1}:v]overlay=(W-w)/2:H-h-40:enable='between(t,{(b - a) * .47 * j},{(b - a) * (.47 if j < n - 1 else 1)})'[v{j + 1}]"
    ff("-ss", a, "-t", b - a, "-i", cl(clip), *ins, "-filter_complex", vf + f";[0:a]{VOX}[a]", "-map", f"[v{n}]", "-map", "[a]", "-threads", 3, *X264, out)


def long_main():
    """The recording at normal speed, ATB facecam bottom-left, counter + best pulls under it."""
    ff("-t", 2.5, "-i", CL / "last.mp4", "-an", "-vf", "fps=30,scale=480:270,split[a][b];[b]reverse[r];[a][r]concat=n=2", *X264[:8], OUT / "idle.mp4")
    ins = ["-ss", A, "-t", B - A, "-i", SRC, "-stream_loop", -1, "-t", B - A, "-i", OUT / "idle.mp4"]
    vf = ("[0:v]setpts=PTS-STARTPTS,fps=30,scale=1920:905:flags=lanczos,eq=saturation=1.12:contrast=1.04,pad=1920:1080:0:0:0x080A18,setsar=1[g];"
          "[1:v]pad=492:282:6:6:0xFFE100[c0];[g][c0]overlay=20:610[v0]")
    duck = "+".join(f"between(t,{t - A},{t - A + b - a})" for t, _, a, b, _ in LONG)      # game sound drops while ATB shouts
    af, mix, i, v = f"[0:a]volume=0.6,volume=0.4:enable='{duck}'[ga]", "[ga]", 2, 0
    for t, clip, a, b, caps in LONG:
        T, D = t - A, b - a
        ins += ["-ss", a, "-t", D, "-i", cl(clip)]
        vf += f";[{i}:v]setpts=PTS-STARTPTS+{T}/TB,fps=30,scale=720:405,pad=732:417:6:6:0xFFE100[c{i}];[v{v}][c{i}]overlay=20:475:enable='between(t,{T},{T + D})':eof_action=pass[v{v + 1}]"
        af += f";[{i}:a]asetpts=PTS-STARTPTS,{VOX},aresample=48000,adelay={int(T * 1000)}:all=1[a{i}]"; mix += f"[a{i}]"; i += 1; v += 1
        for j, s in enumerate(caps):
            c = plate(s, 110, Y if j == len(caps) - 1 else W_, 1080); q = OUT / f"l{i}_{j}.png"; c.save(q); ins += ["-i", q]
            cut = [T, T + D * .45, T + D] if len(caps) > 1 else [T, T + D]
            vf += f";[v{v}][{i}:v]overlay=1330-w/2:640:enable='between(t,{cut[j]},{cut[j + 1]})'[v{v + 1}]"; i += 1; v += 1
    bars = []
    for j, (t, n, got) in enumerate(COUNT):
        img = Image.new("RGBA", (1920, 175), (8, 10, 24, 255)); d = ImageDraw.Draw(img); d.rectangle((0, 0, 1920, 6), fill=Y)
        d.text((40, 92), LABEL, font=font("Anton-Regular.ttf", 56), fill=W_, anchor="lm")
        d.text((440 if not TOTAL else 400, 90), f"{n + BASE:,}" if not TOTAL else f"{n + BASE}/{TOTAL}" if n <= TOTAL else f"{n} (+{n - TOTAL})", font=font("Anton-Regular.ttf", 96), fill=Y, anchor="lm")
        d.text((800, 92), "BEST PULLS", font=font("Anton-Regular.ttf", 48), fill=W_, anchor="lm")
        slots(img, 1030, 22, 138, got, 126)
        q = OUT / f"bar{j}.png"; img.convert("RGB").save(q)
        bars.append(f"file '{q.as_posix()}'\nduration {(COUNT[j + 1][0] if j + 1 < len(COUNT) else B + 1) - t:.3f}\n")
    lst = OUT / "bars.txt"; lst.write_text("".join(bars) + bars[-1].split("\n")[0] + "\n")      # one bar track: 23 separate overlays took 17 minutes
    ins += ["-f", "concat", "-safe", 0, "-i", lst]; vf += f";[{i}:v]fps=30[bars];[v{v}][bars]overlay=0:905:eof_action=repeat[v{v + 1}]"; v += 1
    n = mix.count("[")
    ff(*ins, "-filter_complex", vf + ";" + af + f";{mix}amix=inputs={n}:normalize=0:duration=first[a]", "-map", f"[v{v}]", "-map", "[a]", "-t", B - A, *X264, OUT / "l1.mp4")


def long():
    with ThreadPoolExecutor(2) as ex:
        jobs = [ex.submit(long_main), ex.submit(full, *OPEN, OUT / "l0.mp4"),
                ex.submit(full, *CLOSE, OUT / "l2.mp4")]
        [j.result() for j in jobs]
    off = OPEN[2] - OPEN[1] - A
    fx = [("impact" if g > (COUNT[i - 1][2] if i else 0) else "pop", t + off) for i, (t, n, g) in enumerate(COUNT) if n]
    join([OUT / f"l{k}.mp4" for k in range(3)], OUT / "draft_long.mp4", fx,  # one uniform encode: the parts have different colour tags
         UNIFORM)
    print("long ok")


def all_part(name, base, group="all"):
    """One recording of the long video, counter going on from the one before."""
    out = packrec.REC[group]["OUT"]
    use(name); globals().update(OUT=out / f"w_{name}", BASE=int(base), TOTAL=packrec.REC[group]["TOTAL"]); OUT.mkdir(parents=True, exist_ok=True)
    long_main(); (OUT / "l1.mp4").replace(out / f"{name}.mp4")


# one long video from several recordings: an ATB line before each, one counter going on, the best ending last
PLANS = {
    "all": [("cold", ("two", 1.35, 2.7, ["349 DRAFTS"])), ("i_d", ("need", 2.4, 6.75, ["FIRST: 100 DRAFTS", "AND I NEED HYYPIÄ!"])), ("d", 0),
            ("i_s", ("last", 0.0, 2.5, ["NEXT: CAPRICORN", "70 DRAFTS FOR VIDIĆ"])), ("s", 110), ("i_a", ("last", 0.0, 2.5, ["NEXT: WINTER SALE", "PICK 1 OF 3!"])), ("a", 180),
            ("i_c", ("last", 0.0, 2.5, ["LAST ONE: 130 DRAFTS", "FOR SHEARER!"])), ("c", 219), ("end", ("last", 0.0, 2.5, ["349 DRAFTS", "WORTH IT?"]))],
    "jall": [("cold", ("two", 1.35, 2.7, ["80,100 FC POINTS"])), ("i_v", ("last", 0.0, 2.5, ["3 BOARDS, 3 LEGENDS", "FIRST: VARANE 124"])), ("jv", 0),
             ("i_h", ("last", 0.0, 2.5, ["24,050 GONE", "NEXT: HAMŠÍK 124"])), ("jh", 24050), ("i_r", ("last", 0.0, 2.5, ["48,100 GONE", "LAST: PICK 1 FROM 5"])), ("jr", 48100),
             ("end", ("last", 0.0, 2.5, ["80,100 FC POINTS", "WORTH IT?"]))],
}


def all_long(group="all"):
    out = packrec.REC[group]["OUT"]; out.mkdir(parents=True, exist_ok=True); plan = PLANS[group]
    todo = [subprocess.Popen([sys.executable, "-m", "fmm.packvideo", "part", n, str(x), group]) for n, x in plan if isinstance(x, int) and not (out / f"{n}.mp4").exists()]
    if any([q.wait() for q in todo]):
        raise RuntimeError("a part failed")
    t, fx, parts = 0, [], []
    for name, x in plan:
        p = out / f"{name}.mp4"
        if isinstance(x, tuple):
            full(*x, p); dur = x[2] - x[1]
        else:
            use(name)
            fx += [("impact" if g > (COUNT[i - 1][2] if i else 0) else "pop", t + c - A) for i, (c, n, g) in enumerate(COUNT) if n]
            print(name, "starts", f"{int(t // 60)}:{int(t % 60):02d}", flush=True); dur = B - A
        parts.append(p); t += dur
    use(group); join(parts, out / "draft_long.mp4", fx, UNIFORM)
    print("all ok", round(t, 1))


if __name__ == "__main__":
    if sys.argv[1] == "all":
        sys.exit(all_long())
    if sys.argv[1] == "jall":
        sys.exit(all_long("jall"))
    if sys.argv[1] == "part":
        sys.exit(all_part(*sys.argv[2:]))
    use(sys.argv[1])
    {"short": short, "long": long, "clean": mute_song}[sys.argv[2]]()
