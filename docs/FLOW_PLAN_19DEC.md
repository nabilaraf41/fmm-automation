# ATB Google Flow plan — make from 19 Dec 2026

Why: every post type now has an ATB clip, but 8 formats share 2-4 generic lines ("n_p03", "n_p06"),
viewers hear the same voice line daily, and a YouTube comment said the voice "screams loud".
Goal: one fitting line per format, calm-confident delivery, and every clip loops (last frame = first frame).

## Rules for every clip (from the ATB host rules)
- Use the Flow character "ATB" (reference: assets/atb/ATB_face_flow.png), voice Charon.
- Realistic, same room (purple/red LED gaming room), black FMM jersey. No on-screen text, no light sweeps.
- Phone: only the BACK faces the camera. Never bald-looking frames.
- **Talk, don't shout**: normal volume, confident, a smile. (The "AI screams loud" comment, 2 Dec.)
- **Loop**: start and end in the same pose (looking at the camera, phone at chest), 6-8 s.
- 16:9, 1080p, highest quality. Download, name exactly as below, drop in the Drive folder → I wire it in.

## Clips (priority order)

| # | File name | Used for | ATB says (≤ 8 words) | Acting |
|---|---|---|---|---|
| 1 | `v_stop_1.mp4` | Stop game (daily) | "Bet you can't stop on him." | smirk, taps phone back, raises eyebrow |
| 2 | `v_stop_2.mp4` | Stop game | "Pause it. Right now. Go!" | points at camera, quick |
| 3 | `v_stop_3.mp4` | Stop game | "Comment how many tries it took." | leans in, grin |
| 4 | `v_guess_1.mp4` | Guess the player (Wed+Sat) | "Only real fans get this one." | squints at phone, then camera |
| 5 | `v_guess_2.mp4` | Guess the player | "Who is it? Drop it below." | hand on chin |
| 6 | `v_attack_1.mp4` | Best attack (Wed+Sat) | "Which trio would you pick?" | counts 1-2-3 on fingers |
| 7 | `v_build_1.mp4` | Back four / Front three | "Build it. Tell me your four." | rubs hands, focused |
| 8 | `v_build_2.mp4` | Back four / Front three | "Cheap, but this works. Trust me." | nods, thumbs up |
| 9 | `v_choose_1.mp4` | Choose 1 (6 s) | "One card only. Choose fast." | holds up one finger |
| 10 | `v_old_1.mp4` | Old card battles (Wed+Sun) | "Then or now? Be honest." | nostalgic smile, shrugs |
| 11 | `v_old_2.mp4` | Old card battles | "Twenty eighteen hits different." | laughs, shakes head |
| 12 | `v_family_1.mp4` | Family concept (Sat) | "Like father, like son?" | raised eyebrow, grin |
| 13 | `v_teaser_1.mp4` | Tuesday teaser | "EA dropped a hint. Who is it?" | whisper-close to camera |
| 14 | `v_shards_1.mp4` | Shard guide / shard cost | "Save your shards. Watch this first." | calm, serious |
| 15 | `v_top10_1.mp4` | Top 10 (07:00 + 19:00) | "Number one surprised me." | slight shock, then smile |
| 16 | `v_code_1.mp4` | Redeem codes | "New code. Claim it before it's gone." | excited but not shouting |
| 17 | `v_meme_no.mp4` | ATB meme (Reel version) | (no words) | slow head shake "no", hand up |
| 18 | `v_meme_yes.mp4` | ATB meme (Reel version) | (no words) | points, big approving smile |

## Photos (Flow image, 4K)
| File | Used for |
|---|---|
| `p_thinking.png` | Guess / Choose 1 covers (hand on chin) |
| `p_nostalgic.png` | Old card battle covers (looking at an old phone, smiling) |
| `p_counting.png` | Best attack covers (3 fingers up) |
| `p_whisper.png` | Teaser covers (hand next to mouth, secret) |
| `p_no.png` / `p_yes.png` | Fresh ATB meme pair (new pose, same jersey) |

## After you drop them in Drive
Type **"Flow done"**. I add each clip to its format in fmm/atb.py (VOICE), brighten it like the others,
check the loop, and the next posts use them. Old clips stay as backups.
