---
name: fmm-flow-recipe
description: Google Flow recipe that gave 38/38 usable-looking ATB clips at half price; where the clips are
metadata:
  node_type: memory
  type: reference
  originSessionId: fd031bbe-eab2-42b6-ba9e-fd167f7ffafc
  modified: 2026-12-18T18:53:11.212Z
---

3 Dec 2026, account nabilaraf41 (credits 0, refresh 15 Dec): character portrait = his REAL photo (uploaded, not generated), body = ATB at desk, phone sideways, no TV studio (img_124 crop), voice "Charon custom" calm. Model **Omni 1.1 Flash 720p = 12 credits** (1.2 = 24). Prompt must say: one continuous shot, static camera, same room, no cuts/studio/microphone, phone SIDEWAYS, plain back to camera, say the line once, return to starting pose. 8-10 videos per agent message; approve; test ONE first.
Clips: assets/flow_new/atb_final/v2_<use>_<line>.mp4 (gitignored, PC only, transcripts verified with faster-whisper in .venv312). 27 wired into fmm/atb.py VOICE on 3 Dec (assets/atb_flow); seasonal ones (christmas, newyear, toty) not yet. Defects: v2_pack_joy_MUTE (gibberish, mute it), v2_long_outro_CUT (repeats "is tomorrow", cut). First account's 24 (videos/): lines fine, but 05 12 15 16 19 21 change room and 01-03 11 16 19 hold a mic: don't use.
19 Dec: owner's brother's site member.trendintools.com/flow (Ultra, 45k credits; Veo 3.1 Lite 720p 8s = 5 credits; owner: "dont go anywhere else"). Ingredients real_face.jpg + img_124.jpg; submit only with a REAL Return key (JS clicks don't submit); download = thumbnail base URL + "=m22" fetched in-page, POSTed to a local 127.0.0.1 receiver via an iframe's fetch (owner can't click save dialogs). 37 clips -> assets/atb_flow, wired. Watch for clips that read the prompt aloud (whisper check). TOTY/Xmas/follow lines saved, not wired.
25 Dec: owner's own account again (flow.google.com/u/1, project "Dec 25"): Veo 3.1 Lite = 10 credits a clip (~220 left), Nano Banana images = 0 credits (4:5, x4, 2k). Best wording: "plain black jersey whose ONLY mark is the FMM badge, no sportswear brand logos anywhere, no text, no subtitles". Check every take for logos, fake subtitles, mumbling (whisper). Photo download = thumbnail base + "=s0?authuser=1". TOTY-out / TOTY-XI / TOTY-save clips are in assets/atb_flow, waiting for the TOTY release.
See [[fmm-atb-host]]. Never open his other Flow projects.
28 Dec: 7 pack clips made with the ATB character (Veo 3.1 Lite, 10 credits each, 7 of 7 usable; about 82 credits left until 9 Jan). Direct fetch of clip links is blocked now: catch the blob from the app's own Download (hook URL.createObjectURL and the anchor click), then POST it to the local receiver.
