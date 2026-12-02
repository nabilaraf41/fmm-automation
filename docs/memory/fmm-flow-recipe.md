---
name: fmm-flow-recipe
description: Google Flow recipe that gave 38/38 usable-looking ATB clips at half price; where the clips are
metadata:
  type: reference
---
3 Dec 2026, account nabilaraf41 (credits 0, refresh 15 Dec): character portrait = his REAL photo (uploaded, not generated), body = ATB at desk, phone sideways, no TV studio (img_124 crop), voice "Charon custom" calm. Model **Omni 1.1 Flash 720p = 12 credits** (1.2 = 24). Prompt must say: one continuous shot, static camera, same room, no cuts/studio/microphone, phone SIDEWAYS, plain back to camera, say the line once, return to starting pose. 8-10 videos per agent message; approve; test ONE first.
Clips: assets/flow_new/atb_final/v2_<use>_<line>.mp4 (gitignored, PC only, transcripts verified with faster-whisper in .venv312). 27 wired into fmm/atb.py VOICE on 3 Dec (assets/atb_flow); seasonal ones (christmas, newyear, toty) not yet. Defects: v2_pack_joy_MUTE (gibberish, mute it), v2_long_outro_CUT (repeats "is tomorrow", cut). First account's 24 (videos/): lines fine, but 05 12 15 16 19 21 change room and 01-03 11 16 19 hold a mic: don't use.
See [[fmm-atb-host]]. Never open his other Flow projects.
