"""ATB (owner, host of FMM) assets: round face badges for photo posts, reaction clips for the top of Reels.

assets/atb_face/badge_*.png  - round face badges (from the owner's Google Flow ATB character clips)
assets/atb_clips/*.mp4       - 1080x608 silent reaction clips, shown in the top part of photo Reels
Owner rule: every post shows ATB; never a clip/frame where he looks bald or the phone screen faces the camera.
"""
import hashlib
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
BADGES = sorted((ROOT / "assets" / "atb_face").glob("badge_*.png"))
CLIPS = sorted((ROOT / "assets" / "atb_clips").glob("*.mp4"))


def _pick(items, seed):
    if not items:
        return None
    return items[int(hashlib.md5(str(seed).encode()).hexdigest(), 16) % len(items)]


def badge(seed):
    return _pick(BADGES, seed)


PACK = sorted((ROOT / "assets" / "atb_pack").glob("*.mp4"))  # pack reactions WITH his voice (lines fit any pull)
EA = sorted((ROOT / "assets" / "atb_ea").glob("*.mp4"))  # EA-logic comedy + hooks WITH his voice ("EA... why?")


# owner (12 Nov): followers asked for sound -> every Reel gets ATB's VOICE with a line that fits the post
# (lines transcribed into content/atb_voice.json). Post type -> clips whose line suits it.
_A = ROOT / "assets"
VOICE = {k: [_A / x for x in v] for k, v in {
    "statrank": ["atb_pack/n_j07.mp4", "atb_pack/p_038.mp4", "atb_pack/n_p03.mp4", "atb_pack/p_001.mp4", "atb_pack/n_p06.mp4"],
    "rank10": ["atb_pack/n_j07.mp4", "atb_pack/p_038.mp4", "atb_pack/n_p03.mp4", "atb_pack/p_001.mp4"],
    "xi": ["atb_pack/n_j03.mp4", "atb_pack/n_j06.mp4", "atb_pack/n_p03.mp4", "atb_pack/n_p02.mp4"],
    "choose": ["atb_pack/n_p03.mp4", "atb_clips/46_stunned_blink.mp4", "atb_pack/n_p06.mp4", "atb_pack/p_001.mp4"],
    "newcard": ["atb_pack/p_071.mp4", "atb_pack/p_076.mp4", "atb_pack/n_j03.mp4", "atb_pack/n_j06.mp4"],
    "review": ["atb_pack/p_076.mp4", "atb_pack/n_j03.mp4", "atb_pack/n_j06.mp4", "atb_pack/n_j07.mp4"],
    "code": ["atb_pack/n_p02.mp4", "atb_pack/n_p10.mp4", "atb_pack/p_045.mp4", "atb_clips/02_celebration.mp4"],
    "leak": ["atb_pack/n_p06.mp4", "atb_pack/n_p03.mp4", "atb_pack/p_046.mp4"],
    "goal": ["atb_long/goal_01.mp4", "atb_long/goal_03.mp4", "atb_pack/p_032.mp4", "atb_clips/34_goal_celebration.mp4"],
    "stopgame": ["atb_pack/n_p06.mp4", "atb_pack/n_p03.mp4"],
    "default": ["atb_pack/n_p03.mp4", "atb_pack/n_j07.mp4", "atb_pack/p_038.mp4", "atb_clips/01_shocked.mp4",
                "atb_clips/49_nodding_hype.mp4"],
}.items()}


# 3 Dec: owner's Flow clips (phone sideways, calm voice, lines checked): the line names the format, so they replace the generic ones
_F = lambda *n: [_A / "atb_flow" / f"v2_{x}.mp4" for x in n]
VOICE.update({
    "statrank": _F("top10_favourite", "top10_surprised", "top10_respect"),
    "rank10": _F("top10_favourite", "top10_surprised", "top10_respect"),
    "choose": _F("choose_fast", "choose_hard"),
    "vs": _F("choose_hard"),
    "legendvs": _F("choose_hard"),
    "guess": _F("guess_fans", "guess_who"),
    "attacks": _F("attack_trio", "attack_destroy"),
    "legends": _F("attack_trio"),
    "backfour": _F("build_four", "build_cheap"),
    "frontthree": _F("build_three", "build_cheap"),
    "xi": _F("build_cheap"),
    "shardguide": _F("shards_save", "shards_price"),
    "shardcost": _F("shards_price", "shards_save"),
    "code": _F("code_new", "code_free"),
    "teaser": _F("teaser_hint"),
    "atb_meme": _F("meme_ea_again"),
    "oldcards": _F("old_then", "old_2018"),
    "family": _F("family_like"),
    "stopgame": _F("stop_bet", "stop_pause", "stop_toofast", "stop_tries", "stop_blink", "stop_99percent"),
})
# 19 Dec: 37 more Flow clips (owner's photo, lines whisper-checked); TOTY / Christmas / follow ones wait in atb_flow
VOICE.update({
    "podium": _F("podium_top3", "podium_1", "podium_2", "podium_3", "podium_4"),
    "vs": _F("choose_hard", "vs_1", "vs_2", "vs_3", "vs_4", "vs_5"),
    "legendvs": _F("choose_hard", "legend_1", "legend_2", "legend_3", "legend_4"),
    "choose": _F("choose_fast", "choose_hard", "choose_1", "choose_2", "choose_3", "choose_4"),
    "statrank": _F("top10_favourite", "top10_surprised", "top10_respect", "top10_1", "top10_2", "top10_3", "top10_4", "top10_5"),
    "rank10": _F("top10_favourite", "top10_surprised", "top10_respect", "top10_1", "top10_2", "top10_3", "top10_4", "top10_5"),
    "stopgame": _F("stop_bet", "stop_pause", "stop_toofast", "stop_tries", "stop_blink", "stop_99percent", "stop_1", "stop_2", "stop_3", "stop_4", "stop_5", "stop_6", "stop_7", "stop_8", "stop_9", "stop_10", "stop_11", "stop_12"),
    "shardguide": _F("shards_save", "shards_price", "shard_1", "shard_2", "cheap_beast", "shard_3", "shard_4", "shard_5"),
    "shardcost": _F("shards_price", "shards_save", "shard_1", "shard_3", "shard_4"),
    "code": _F("code_new", "code_free", "code_1", "code_2", "code_3"),
    "newcard": _F("newcard_1", "newcard_2", "newcard_3"),
    "review": _F("review_1", "review_2", "review_3"),
    "pack": _F("pack_open", "pack_walkout", "pack_2", "pack_3", "pack_4"),
    "worth": _F("worth_1", "event_new", "worth_2"),
    "event": _F("event_new", "event_skip", "event_3"),
    "gem": _F("gem_1", "gem_2", "gem_3"),
    "atb_meme": _F("meme_ea_again", "meme_2", "meme_3"),
    "prime": _F("prime_1", "prime_2", "prime_3"),  # 25 Dec: own lines for the Fri / Sat edits (TOTY lines: fmm/toty.py)
    "real": _F("real_1", "real_2"),
    "budgetteam": _F("build_cheap", "shards_save"),  # fmm/formation.py BUDGET
    "formation": _F("top10_surprised", "podium_1"),  # countdown to number 1 (fmm/formation.py)
    "cardwall": _F("shards_price", "shard_1", "shard_2", "shard_3", "shard_4", "shard_5", "top10_surprised"),  # fmm/cardwall.py
    "toty": _F("toty_out"),  # release day only (fmm/newplayers.py)
})


def voiced(kind):
    """A voiced ATB clip whose line fits this post type (least recently used); default lines otherwise."""
    items = [c for c in VOICE.get(kind or "", VOICE["default"]) if c.exists()] or [c for c in VOICE["default"] if c.exists()]
    return clip(kind, items=items) if items else None


def clip(seed=None, pool=None, items=None):
    """Least-recently-used reaction clip (owner: never the same clip again and again). Usage is saved in
    content/clips_state.json -> "atb_used" (merged by fmm.savestate), so it rotates across cloud runs."""
    import datetime as dt, json
    items = items or {"pack": PACK, "ea": EA}.get(pool) or CLIPS
    if not items:
        return None
    sf = ROOT / "content" / "clips_state.json"
    st = json.loads(sf.read_text(encoding="utf-8")) if sf.exists() else {}
    used = st.setdefault("atb_used", {})
    # never-used first, shuffled (so rooms/places mix instead of one batch in a row), then the one used longest ago;
    # a clip comes back only after every other clip in its pool was used
    c = min(items, key=lambda p: (used.get(p.name, ""), hashlib.md5(p.name.encode()).hexdigest()))
    used[c.name] = dt.datetime.now().isoformat(timespec="seconds")
    sf.write_text(json.dumps(st, indent=1, ensure_ascii=False), encoding="utf-8")
    return c


def _has_audio(p):
    import subprocess
    return bool(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index",
                                "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout.strip())


def secs(p):
    """Seconds of voice to play once: the clip's own length, so no line is cut (25 Dec) and a looped clip never repeats it."""
    import subprocess
    d = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                       capture_output=True, text=True).stdout
    return round(min(8.0, float(d)) - 0.05, 2)


def box(mp4, seed, y=140, pool=None, voice=None):
    """Reaction video: ATB's clip boxed top-right over a Reel for its whole length (in place). Owner rule:
    no Reel without his video. Keeps the Reel's own audio; pool="ea" also mixes in his voice line (once, whole)."""
    import subprocess
    c = voiced(voice) if voice else clip(seed, pool=pool)
    if not c:  # no Reel without ATB: raising stops the build, so nothing posts
        raise RuntimeError(f"no ATB clip ({pool or 'atb_clips'}): Reel not made")
    mp4 = Path(mp4)
    tmp = mp4.with_name(mp4.stem + "_atb.mp4")
    fc = f"[1:v]scale=440:248,pad=452:260:6:6:color=0xE11D2E[p];[0:v][p]overlay=W-w-28:{y}:shortest=1[v]"
    amap, acodec = ["-map", "0:a?"], ["-c:a", "copy"]
    if (pool == "ea" or voice) and _has_audio(c):
        voice = f"[2:a]atrim=0:{secs(c)},asetpts=PTS-STARTPTS,volume=1.0,apad"
        if _has_audio(mp4):
            fc += f";{voice}[vo];[0:a]volume=0.6[g];[g][vo]amix=inputs=2:duration=first:normalize=0[a]"
        else:
            fc += f";{voice}[a]"
        amap, acodec = ["-map", "[a]", "-shortest"], ["-c:a", "aac", "-b:a", "160k"]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mp4), "-stream_loop", "-1", "-an", "-i", str(c), "-i", str(c), "-filter_complex",  # voice from a 2nd, unlooped input: one looped input for both ended Reels at 8 s (25 Dec)
                    fc, "-map", "[v]", *amap, "-c:v", "libx264", "-preset", "medium", "-crf", "19",
                    "-pix_fmt", "yuv420p", *acodec, "-movflags", "+faststart", str(tmp)], check=True)
    tmp.replace(mp4)
    return mp4


def add_badge(img, seed, size=150, margin=22, bottom=78):
    """Small round ATB face in the bottom-right corner of a photo post, above the footer line."""
    b = badge(seed)
    if not b:  # every post shows ATB: no badge -> no photo
        raise RuntimeError("no ATB badge in assets/atb_face: photo not made")
    face = Image.open(b).convert("RGBA").resize((size, size), Image.LANCZOS)
    out = img.convert("RGBA")
    out.alpha_composite(face, (out.width - size - margin, out.height - size - bottom))
    return out.convert("RGB")


if __name__ == "__main__":
    assert badge("x") == badge("x"), "deterministic badge"
    im = add_badge(Image.new("RGB", (1080, 1350), (10, 10, 10)), "test")
    assert im.size == (1080, 1350) and im.getpixel((1080 - 22 - 75, 1350 - 78 - 75)) != (10, 10, 10)
    assert all(c.exists() for v in VOICE.values() for c in v if c.parent.name == "atb_flow"), "missing Flow clip"
    assert all(5 < secs(c) <= 7.95 for c in CLIPS[:3]), "voice length"
    print(len(BADGES), "badges,", len(CLIPS), "clips: ok")
