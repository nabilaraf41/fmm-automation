"""Turn a branded post (or any image) into a 9:16 Reel/Short with slow zoom + music.

Usage:  python -m fmm.reel output/day1_tip.png [music.mp3] [seconds]
Output: output/<name>_reel.mp4 (1080x1920, H.264, 30fps) â€” fits FB Reels, IG Reels, YT Shorts.
"""
import subprocess, sys
from pathlib import Path
from PIL import Image, ImageFilter

FPS = 30


def make_frame(src: Path) -> Path:
    """Place the 4:5 post on a blurred 9:16 canvas."""
    post = Image.open(src).convert("RGB")
    canvas = post.resize((1080, 1920)).filter(ImageFilter.GaussianBlur(40))
    canvas = Image.blend(canvas, Image.new("RGB", canvas.size, (5, 5, 5)), 0.55)
    post = post.resize((1080, 1350))
    canvas.paste(post, (0, (1920 - 1350) // 2))
    out = src.with_name(src.stem + "_916.png")
    canvas.save(out)
    return out


TOP = 470  # 3 Dec: ATB clip cropped to 1080x470 (face kept) so the post gets bigger and still ends above the sub badge


def make_frame_atb(src: Path) -> Path:
    """9:16 canvas with room for the ATB clip on top and the post below it."""
    post = Image.open(src).convert("RGB")
    canvas = post.resize((1080, 1920)).filter(ImageFilter.GaussianBlur(40))
    canvas = Image.blend(canvas, Image.new("RGB", canvas.size, (5, 5, 5)), 0.55)
    h = 1430 - TOP  # 3 Dec: post ends above the sub badge (y 1464) even at the 2% zoom pulse (it grows from the top-left: 1430*1.02=1459); badge never moves
    w = round(post.width * h / post.height)
    if w > 1000:  # very wide posts: fit the width instead
        w, h = 1000, round(post.height * 1000 / post.width)
    post = post.resize((w, h), Image.LANCZOS)
    canvas.paste(post, ((1080 - w) // 2, TOP))
    out = src.with_name(src.stem + "_916.png")
    canvas.save(out)
    return out


def make_reel(src, music=None, seconds=8, kind=None):
    src = Path(src)
    from fmm import atb
    top = atb.voiced(kind) or atb.clip(src.stem)  # owner: ATB's voice is a must, with a line that fits the post  # owner rule: ATB reacts in the top part of every photo Reel
    if not top:  # no Reel without ATB: raising stops poster.post, so nothing posts
        raise RuntimeError("no ATB clip in assets/atb_clips: Reel not made, post stopped")
    frame = make_frame_atb(src) if top else make_frame(src)
    out = src.with_name(src.stem + "_reel.mp4")
    n = seconds * FPS
    # 4K source + gentle zoom keeps small stat text crisp; unsharp offsets the platforms' recompression
    vf = (f"scale=4320:-1:flags=lanczos,zoompan=z='min(zoom+0.0003,1.05)':x='iw/2-(iw/zoom/2)':"
          f"y='ih/2-(ih/zoom/2)':d={n}:s=1080x1920:fps={FPS},unsharp=5:5:0.8,format=yuv420p")
    start = 0
    if not music:  # copyright-safe library track (fmm.music), else a silent track: platforms prefer an audio stream
        from fmm import music as lib
        music, start = lib.pick()
    if top:
        vf = None  # no zoom: it would crop the clip; the post stays still and sharp below the clip
        # no fade-in: frame 0 is what platforms show when a cover is missing (black covers before)
        fc = (f"[0:v]fps={FPS},format=yuv420p[bg];[1:v]scale=1080:-2,crop=1080:{TOP}:0:30,fps={FPS}[t];"
              # 3 punch-zoom pulses on the post (a new visual beat every ~3 s, motion-reel study), ATB clip stays still
              "[bg]scale=w='2*trunc(540*(1+0.02*(exp(-pow((t-1.5)/0.22,2))+exp(-pow((t-4.5)/0.22,2))+exp(-pow((t-7.5)/0.22,2)))))':"
              "h=-2:eval=frame,crop=1080:1920:(iw-1080)/2:(ih-1920)/2[bgz];"
              f"[bgz][t]overlay=0:0:shortest=0,unsharp=5:5:0.6,format=yuv420p[v]")
        # cover = the post with ATB's reaction on top (used for IG cover, FB + YT thumbnail via cover_for)
        cov = Image.open(frame).convert("RGB")
        snap = out.with_name(out.stem + "_top.png")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "2", "-i", str(top), "-frames:v", "1",
                        "-vf", f"scale=1080:-2,crop=1080:{TOP}:0:30", str(snap)], check=True)
        cov.paste(Image.open(snap).convert("RGB"), (0, 0))
        snap.unlink()
        cov.save(out.with_name(out.stem + "_cover.jpg"), quality=92)
        cmd = ["ffmpeg", "-y", "-loop", "1", "-i", str(frame), "-stream_loop", "-1", "-an", "-i", str(top)]
        cmd += ["-ss", str(start), "-i", str(music)] if music else ["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo"]
        cmd += ["-i", str(top)]  # voice from a 2nd, unlooped input: one looped input for both ended Reels at 8 s (25 Dec)
        # owner: music low under everything; ATB's voice only on clips whose line fits any post (those keep audio)
        voice = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index",
                                "-of", "csv=p=0", str(top)], capture_output=True, text=True).stdout.strip()
        fc += f";[2:a]volume={0.3 if voice else 0.45}[m]"
        if voice:  # voice once (not looped), then music only
            fc += f";[3:a]atrim=0:{atb.secs(top)},asetpts=PTS-STARTPTS,volume=1.0,apad[vo];[vo][m]amix=inputs=2:duration=longest:normalize=0[a]"
        else:
            fc += ";[m]anull[a]"
        cmd += ["-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-t", str(seconds), "-c:v", "libx264", "-preset", "slow",
                "-crf", "16", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(out)]
        subprocess.run(cmd, check=True, capture_output=True)
        frame.unlink()
        return out
    cmd = ["ffmpeg", "-y", "-loop", "1", "-i", str(frame)]
    if music:
        cmd += ["-ss", str(start), "-i", str(music), "-af", f"loudnorm=I=-18:TP=-1.5"]
    else:
        cmd += ["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo"]
    cmd += ["-vf", vf, "-t", str(seconds), "-c:v", "libx264", "-preset", "slow", "-crf", "16",
            "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", str(out)]
    subprocess.run(cmd, check=True, capture_output=True)
    frame.unlink()
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    print("made", make_reel(a[0], a[1] if len(a) > 1 else None, int(a[2]) if len(a) > 2 else 8))
