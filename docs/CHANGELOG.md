# FMM daily change log

One block per day: what changed, why, and what was decided NOT to do. Newest first.
Read this (plus HANDOVER.md) instead of old chat history. Claude reads it once a day (first message of the day) before suggesting anything.

## Switched OFF (don't suggest these again without new numbers)
- ATB meme (9 Dec: ~430 views, 0 follows) · teaser (9 Dec: 92 views) · old cards battles (11 Dec: median 760)
- Weekly recap (11 Dec: 4 views) · pack-opening Reels at 22:00 (11 Dec: median 564; manual "pack" still works)
- Stop-game / winner reposts (11 Dec: repeats killed views) · 10 AM + 3 PM extra stop games (12 Dec, too many posts)
- Daily green screen (12 Dec; Thursday reveal only)

## 17 Dec 2026
- Instagram collab: @royalty_fc_ added, invited on 1 post a day = the daily Top 10 carousel (weakest daily post). `content/collaborators.json` → `prefer`.
- NOT done: weekly repost of top Shorts. Repeats killed views in Nov (Ronaldinho x6 → 8 views); stays removed (11 Dec rule).
- Post times on a 3-hour grid (BDT): 1 AM UK stop game, 4 AM Brazil stop game, 7 AM Top 10, 10 AM US stop game, 1 PM weekly special, 4 PM Choose 1 / duels (was 5 PM), 7 PM Top 10, 10 PM stop game. Was 12:10 / 5 / 7 / 8 AM clustered. Long video stays 11 PM. Extras (ATB meme, leaks) still slot in between.
- Facebook gets every Reel again, same as Instagram / YouTube (cap 9 a day, was 3 of chosen types). Reason: at 3 a day FB still got only 0-20 views, so the limit didn't help.
- Rule: this log is updated every day something changes.

## 16 Dec 2026
- New 8:00 AM BDT stop game for US evening (`ytextra.night_window` "usa").
- Shard Guide also Mon + Thu 1 PM (replaces back four); each day a different part of the team.
- Goalkeeper legend duels get ☠️ instead of 🐐 in the title.
- Comment replies (CMT) run in the cloud every 3 h (`.github/workflows/cmt.yml`); Gemini answers questions, every reply ends with a subscribe / follow hook; never says "no codes".
- Monitor (Apps Script): dropped the false "FB no views" and "no long video" alarms; video alarms need a 2nd Gemini look; emails the weekly report + week plan + a nightly "all checks ran" line, only to ligadobd.
- Facebook: Shard Guide Reels now go to FB too (max 3 FB Reels a day unchanged). Checked: posting app "FMM Publisher" is already Live.
- FB groups: left 10 with 0 approvals since 11 Dec (29 left). Group captions in the group's language from now on.
- YouTube collabs: 10 partners invited on Short eBLrdhuLTtA.
- New formats/shortcuts: Fan Team Rating (demo 18 Dec, not posted), DM shortcut (owner's prompts from IG @nabilaraf41).
- Goal set by owner: 4M views in 30 days (by ~16 Jan 2027).
- Open: duplicate monitor emails at nabilaraf41 come from his own Google account (old script trigger or forward), not from the code.
