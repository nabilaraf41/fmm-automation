# ATB Google Flow plan — make from 19 Dec 2026

Why: every post type now has an ATB clip, but 8 formats share 2-4 generic lines ("n_p03", "n_p06"),
viewers hear the same voice line daily, and a YouTube comment said the voice "screams loud".
Goal: one fitting line per format, calm-confident delivery, and every clip loops (last frame = first frame).

## Rules for every clip (from the ATB host rules)
- Use the Flow character "ATB" (reference: assets/atb/ATB_face_flow.png), voice Charon.
- Realistic, same room (purple/red LED gaming room), black FMM jersey. No on-screen text, no light sweeps.
- Phone: held SIDEWAYS (landscape) in both hands like playing FC Mobile, only the BACK faces the camera (owner 2 Dec: players never hold it upright). Never bald-looking frames.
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

## Batch 2 (owner 3 Dec: ~40-50 videos available) — 30 more, total 48
Same rules (calm voice, loop, back of phone, 6-8 s). Daily formats get 3+ lines so no line repeats within a week.

### More lines for daily formats
| # | File name | Used for | ATB says |
|---|---|---|---|
| 19 | `v_stop_4.mp4` | Stop game | "Ninety-nine percent miss him. You?" |
| 20 | `v_stop_5.mp4` | Stop game | "Too fast? Try again." (shrugs, smiles) |
| 21 | `v_top10_2.mp4` | Top 10 | "Is your favourite on this list?" |
| 22 | `v_top10_3.mp4` | Top 10 | "Number ten deserves more respect." |
| 23 | `v_choose_2.mp4` | Choose 1 | "Only one goes in my team." |
| 24 | `v_choose_3.mp4` | Choose 1 | "Hard choice. I picked number two." |
| 25 | `v_guess_3.mp4` | Guess the player | "Three clues. Ten seconds. Go." |
| 26 | `v_attack_2.mp4` | Best attack | "This trio would destroy anyone." |
| 27 | `v_build_3.mp4` | Back four / Front three | "Under budget. Still unbeatable." |
| 28 | `v_code_2.mp4` | Codes | "Free rewards. Don't miss this one." |

### Seasonal (post dates in brackets)
| # | File name | ATB says / acting |
|---|---|---|
| 29 | `v_xmas_1.mp4` | Santa hat on: "Merry Christmas, FMM family!" (24-25 Dec) |
| 30 | `v_xmas_2.mp4` | Opens a gift box, gold card glow inside, no words (Christmas pack Reels) |
| 31 | `v_newyear_1.mp4` | "New year, new squad. Let's go!" (31 Dec-1 Jan) |
| 32 | `v_toty_1.mp4` | "TOTY is coming. Save everything." (TOTY hype, January) |
| 33 | `v_toty_2.mp4` | Jaw drop, then slow smile, no words (TOTY reveal Reels) |
| 34 | `v_toty_3.mp4` | "Who makes the team? Comment your XI." (TOTY vote) |

### Pack openings + reactions (no words, so they fit any pull)
| # | File name | Acting |
|---|---|---|
| 35 | `r_pack_walkout.mp4` | Leans in, eyes wide, stands up slowly |
| 36 | `r_pack_bad.mp4` | Pulls a bad card, facepalm, laughs |
| 37 | `r_pack_scam.mp4` | Looks at camera: "EA... really?" (the 'EA logic' hook) |
| 38 | `r_rage_quit.mp4` | Calm fake rage: puts phone down, deep breath |
| 39 | `r_clutch.mp4` | Last-minute goal joy, fist pump, quiet "yes" |
| 40 | `r_thinking.mp4` | Hand on chin, looking at phone, 6 s loop |

### Hooks, intros and long-video pieces
| # | File name | Used for |
|---|---|---|
| 41 | `h_hook_1.mp4` | "Stop scrolling. Look at this card." (Reel first second) |
| 42 | `h_hook_2.mp4` | "You're using this player wrong." (tips) |
| 43 | `h_hook_3.mp4` | "This costs zero shards." (budget posts) |
| 44 | `l_intro.mp4` | Long video intro: "Welcome back to FMM, let's play." |
| 45 | `l_outro.mp4` | Long video end: "Subscribe, next match tomorrow." |
| 46 | `l_halftime.mp4` | Long video break: "Halftime. What should I change?" |
| 47 | `v_family_2.mp4` | Family concept: "Could he be better than his dad?" |
| 48 | `v_old_3.mp4` | Old cards: "My first ever FIFA Mobile card..." (smiles) |

### Order to make them
1. Stop game, Top 10, Choose 1 (daily posts first: #1-3, 9, 15, 19-24)
2. Seasonal before their dates (#29-34: Christmas ones by 23 Dec)
3. The rest in any order.
