# FMM daily change log

One block per day: what changed, why, and what was decided NOT to do. Newest first.
Read this (plus HANDOVER.md) instead of old chat history. Claude reads it once a day (first message of the day) before suggesting anything.

## 2 Jan 2027 (late night): private Telegram control bot (owner: "build it")
- BOT.gs (2nd file of the "FMM Monitor" Apps Script project): buttons Go, STATS, Preview, CMT, Skip, Pause / Resume, Note, CHK, BU, IG, RADAR, Add code, Jobs; YT, GRP, GRPS, DM, CYCLE, SPON, SAVE, Start, All, Final are saved as jobs for Claude. Free text = Gemini answers from our own numbers. Answers only the owner's account.
- fmm/botlink.py: the cloud reads skip / pause / codes before every post and again right before it goes out; 7 AM, 1 PM, 4 PM, 10 PM posts are sent to his phone as a preview with a Skip button. Bot not reachable = everything posts as planned.
- MONITOR.gs: alerts also go to Telegram; no "missed" alarm for skipped or paused posts.
- "Final" is now the one word he types each day: it reads the date and runs what is due (jobs and alerts from the phone first), then reports Updates / Change or improve / Your task. Every alert is also saved as a job for Claude. The bot itself is not switched on yet (needs his key + yes to the web address).
- Not done: the bot does not replace Gemini (video checks, comment answers stay as they are); stop games and long videos get no preview (they can be skipped).

## 2 Jan 2027 (11 PM): Telegram bot switched ON, prompts go there now
- Live and locked to the owner. Any typed message, photo, voice or file = a job for Claude (up to 30, full length); ends with ? = Gemini answers, with a "Give it to Claude" button. Every saved job has a Delete button. Forwarded messages are marked as someone else's words.
- CHK no longer fails when GitHub does not answer: it looks at the cloud's own last save.
- Fixed: daily views were not saved from midnight to 2 PM (Instagram gives no number for today before 2 PM and that dropped the whole day), so morning numbers were yesterday's.
- NOT done: voice is not turned into text by the bot (Claude gets the sound file); files over 20 MB stay on Google Drive.

## 2 Jan 2027 (night): card wall Reel built, NOT live yet
- New format `fmm/cardwall.py` from the views study: 12 cards across the full width, name + shard price under each, all visible on frame 1, ATB below, 7 seconds. Lists: goalkeepers, strikers under 30K, centre backs under 30K, Finesse Shot, Trickster, under 5,000 shards, cheapest 124.
- Title = 4 player names, description = all 12 prices. Prices come from FC Mobile Forum.
- Switched off: `cardwall.PLAN` is empty, so nothing posts until the owner has seen the samples and said yes. Then: one week against the stat Top 10.
- NOT done: no slot or format was dropped; stop-game and PlayStyle ideas from the study are still only ideas.

## Switched OFF (don't suggest these again without new numbers)
- ATB meme (9 Dec: ~430 views, 0 follows) · teaser (9 Dec: 92 views) · old cards battles (11 Dec: median 760)
- Weekly recap (11 Dec: 4 views) · pack-opening Reels at 22:00 (11 Dec: median 564; owner brings packs back 28 Dec with NEW recordings)
- Stop-game / winner reposts (11 Dec: repeats killed views) · 10 AM + 3 PM extra stop games (12 Dec, too many posts)
- Daily green screen (12 Dec; Thursday reveal only)
- 22 Dec: long videos (~48 views) · 8 PM extras (leaks, shard cost) · father vs son · hidden gem · pick one of 3
- 23 Dec: 7 PM slot (worst: median 1,122 YT / 1,654 IG, 12-21 Dec) · 10 PM stop game (weakest stop game) · extra VS on Thu + Sun

## 2 Jan 2027
- **New shortcut "Final" (owner):** every shortcut in one run, each source read once, one report (order in CLAUDE.md). First run done today.
- **Instagram replies back to 5 per cloud run** (`cmt.yml`): no new warning since 26 Dec. About 320 Instagram comments wait from the pause; the cloud works through them.
- **CMT by hand:** 1 YouTube + 5 Instagram replies, 0 failed.
- **YT / CYCLE:** 27 new collab invites (9 partners on Eto'o stop game, formation Short, Cech pack Short). The 14 from 31 Dec are all still pending. Sheet updated. Next CYCLE 5 Jan.
- **GRPS:** published in nearly every group since 30 Dec. Nothing newly approved in GRUPO FC MOBILE 2026, FC MOBILE Arab-27, Ea Sports FC Mobile Community: judge again 7 Jan. Counts are now read from each group's page (background reading stopped working).
- **GRP:** TOTY goalkeeper vote in 34 groups, Cech 124 stop game in the 6 video groups.
- **Checked:** all posts of the last 24 h present on their platforms; emails, DMs and Page inbox have nothing to answer, no shop replies.
- **Numbers:** IG 4,151, FB 3,743, YT 2,570.
- **Not done:** no slot, group or partner dropped; no cold DMs or follows (from 9 Jan).
- **Goalkeeper Short (RADAR):** next legend duel is Kahn 124 vs Cech 124 (Wed 6 Jan, 4 PM; `vs.py` LEGENDS, van Basten vs Shevchenko moves one back). A test: Buffon vs Cech made 1,480 views, normal for a duel.
- **Hearts** on 10 new YouTube comments.
- **Targets, checked today:** 4M views in 30 days (17 Dec - 16 Jan): about 720k after 16 days (IG 341k, YouTube ~260k, Facebook 120k), ~45k a day, heading for ~1.35M. YouTube money: 2,579 subscribers (1,000 needed, done), 464k of 10M qualified Shorts views in 90 days (267k on 30 Nov), 3 of 4,000 watch hours.
- **Website, first 20 features live (owner: "do this 2", planned for 6 Jan):** reward icons, NEW badge, copy + open EA, "I used this" tick, redeem guide, help, share, "checked X ago", visitor counter, works offline, and a new Players and Cards page (card of the day, new cards, cheap under 5,000 shards, best by position, weekly Top 10, compare two cards, FMM reviews). Repo fmm-codes: edit `codespage.py` / `cardspage.py`, never index.html. Tested at phone + computer size and offline.
- **Website refresh:** GitHub's timer ran only every ~6 h, so update.yml now waits 40 min, checks, and starts the next run itself. Card data comes from this repo's content/; shard prices stay from the last PC save (31 Dec). The counter uses a free outside service (abacus.jasoncameron.dev).
- **CYCLE, second round today:** 20 more invites: 10 on the Cha Bum Kun Short (fhZx1Zb7d2s), 10 on Dalglish (UVoYPr_G830). The 9 from this afternoon are still pending, no partner mails. Sheet updated. This was the 5 Jan round, done early: next CYCLE 8 Jan.
- **Website, the other 19 features live too (owner: "finish the website things", planned for 13 Jan):** Play page (this or that, guess the player, pack simulator, shard calculator, squad builder with share picture), Guide page (formations, beginner guide, saving tips, TOTY concepts, draft results, event + reset timers), hidden gems, newest posts, follower counts, partners, Work with FMM, and Bangla / Hindi / Portuguese / Indonesian. Followers and newest Instagram posts come from `content/social.json` (`run_cloud.save_social`).
- **Google Flow (owner):** resets 9 Jan, 1:56 PM; after that all credits are for TOTY only.
- **3 new recordings (reward boards, silent) -> 3 Shorts + 1 long, 0 Flow credits:** Hamsik 124 (24,050 FC Points), Varane 124 (24,050), Ballon d'Or pick 1 of 5 (32,000; he already owned all 5, took Ronaldinho again). Counter = FC Points spent (`packrec` jh, jv, jr, jall). Posts: 6 Jan 10 PM Hamsik, 8 Jan 8 PM long, 9 Jan 10 PM Ronaldinho, 12 Jan 10 PM Varane. TOTY concepts moved: left wing 20 Jan, Icons 2 21 Jan, attack 2 22 Jan.
- Kimmich concept picture (0 bytes) repaired.
- **Drive caption writer (owner DM prompt, 2 Jan):** `fmm/describe.py` + "FMM Drive captions" (cloud, every 2 h): each new Drive video is watched by Gemini -> title, caption, description, hashtags in `content/drive_notes.json`. Numbers must match what is on screen, otherwise it is asked again, then marked "check". Posts nothing by itself; `slots.build_pack` uses the caption. First test: all three totals equal to the hand count.
- **Pack texts like the top creators (owner, 2 Jan evening):** 120 pack videos studied (docs/CREATOR_PLAYBOOK.md). `describe.py`: shorter titles in their shapes, #PackOpening, and "📦 Pack" + "⭐ Players" lines written by code from the facts; YouTube also gets the search sentences (`yt_text`). Same lines added to the 9 finished pack videos still to post. Titles of those 9 not changed.
- **Faster cloud (owner, 2 Jan evening):** comment, caption and Telegram jobs download only `fmm` + `content` (3 s, was 1 min 35 s for 3.8 GB); caption job installs ffmpeg only when there is a new video and watches up to 3 videos side by side; `fmm/dm.py` remembers DMs Meta refuses for good (the same ~50 were asked again every hour, ~3.5 min a run). NOT changed: the posting job (codes.yml) still downloads everything, it needs the 2,945 MB of card pictures (assets/cards/rz) when it builds a post.
- **Drive captions:** the pack line always carries the event name too ("Ballon d'Or Selectable Box", was only "Selectable Box").
- **Owner said yes** to the new caption style: it is the standard for every new Drive video.
- **Wrong players in the trio posts (fixed, `attacks.py`):** same surname, other person. Gerd Müller in Germany 2014 (would have posted 3 Jan, 4 PM), Colombia's Torres in Spain 2010, Timothy Weah in Africa Legends, Egypt's Trezeguet in Juventus / France 1998. Also wrong years: Owen in Man United 2008 (now C. Ronaldo), Barcelona 1994 -> 90s, AC Milan 2007 -> AC Milan. All 31 trios looked at by eye. New trio: check the face, not only the name.
- **CHK (evening):** all posts of the last 24 h there, self-tests + next week's photo formats test-built.
- **Views study (owner asked):** docs/CREATOR_PLAYBOOK.md, last section. Main idea: "card wall" lists (full width, prices, 6-7 s) instead of our small Top 10 picture. Proposed only, nothing changed yet.
- **Not done:** no new Flow clips, no extra posts a day (the new videos replace 10 PM posts).

## 1 Jan 2027
- **Long video missed 8 PM (fixed):** Draft F long was refused by YouTube twice: its own tags + our standard long-video tags passed YouTube's 500-character limit. `youtube.fit_tags` now cuts the list at 480. Without it the 349-draft (3 Jan) and Draft B (5 Jan) longs would have failed too. The missed one posts by itself in the next cloud run (ready.py keeps trying for 24 h).
- **Checked:** every other post since 30 Dec is there on its platforms; the Top 10 and the GOALSETTER code reached Telegram by themselves, once each. TOTY votes / concepts test-build fine.
- **Emails + DMs:** nothing to answer. vexora_pm asked to collaborate, but the profile no longer exists.
- **Numbers:** IG 4,150, FB 3,742, YT 2,560. Draft E Short: 5,098 on Instagram, 3x the usual pack Short.
- **GRP:** TOTY CDM vote photo in 34 groups, Star Shards formation Reel in the 6 video groups. Facebook refused the saved helper (`new Function`), so its code was pasted directly; note added in fmm/grp.js.
- **Not done:** no slot, group or partner dropped.

## 31 Dec 2026
- **3 new pack recordings (owner's DM):** Draft E (230 drafts for Čech 124: 4x Rémy 122, De Jong 123), Draft F (190 drafts, Theo 124 in the last pack), Winter Sale Special B (140 drafts, limit reached: Shevchenko 123, Lampard 123). Every recording gets one Short + one long, all before Thu 7 Jan.
- **Pack schedule:** Shorts: E today 1 PM, F today 10 PM (best one), A moved to 1 Jan 10 PM, S 2 Jan 10 PM, B 4 Jan 10 PM. Longs at 8 PM (instead of the 7 PM stop game): F 1 Jan, E 2 Jan, 349 drafts 3 Jan, B 5 Jan. The normal post runs by itself if a file is missing.
- **Pack maker faster** (`packvideo.py`): the counter bar in long videos is one track instead of 23 layers (long E took 35 min).
- **CYCLE:** FARDINFC, Devansh, TIGERFC, Shrinu FC, IND InSANE invited on 3 more Shorts (14 invites; FARDINFC missed one). Sheet updated. Other partners pending since 22 Dec: not re-invited today.
- **Instagram inbox:** nothing from partners or shops; one rude picture request ignored. eafc.uzbekistan accepted its first invite (4 AM post).
- **GRP:** TOTY midfielder vote in 32 groups, Casillas stop game in 6 video groups. **GRPS:** 30 Dec counts kept, next count Mon 4 Jan.
- **Long videos exactly at 8 PM** (`ready.py`): the 30 Dec one went out at 8:41 PM, because a cloud run starts only every ~55 min. The run before 8 PM now waits for the time.
- **Thursday green screen** (`greenscreen.py`): it called an old card "just dropped" when no new card came that week. Old card = "What's in the box?" now.
- **CHK:** photo types, Prime, Card vs real life, VS, formation and green screen test-built, all OK. Group counts saved as stats_31dec.
- **Thursday packs + Flow credits (owner):** he uploads pack recordings every Thursday. I tell him the Flow balance and ask before spending. 132 credits now, reset 9 Jan. Max 80 on 7 Jan, then 160 a week, 200 for TOTY, 210 reserve (docs/memory/fmm-flow-weekly-credits.md).
- **Rule (owner):** always follow every creator / partner we talk with. Instagram follows start again 9 Jan, max 2 a day. Replied to eafc.uzbekistan (already followed).
- **PC space (owner):** pack work files and AI models moved from C: to `D:\FMM Data`, old paths linked, every file compared, tools tested. The cloud is not affected.
- **Telegram (owner):** new account @fc_fmm and public fan channel t.me/fcmobilemania with our name, logo and text. Not done: nothing posts there automatically yet.
- **Chat export (owner):** `fmm/export_chat.py` has a `SKIP` list; chat 4682857a is never exported again. Don't remove it. Other chats export as before.
- **Telegram fan channel posts by itself (owner):** bot @fcmobilemania_bot (admin of t.me/fcmobilemania only, post rights only), `fmm/telegram.py`, called at the end of `poster.post` / `post_carousel`. Sends codes, new cards, Top 10s (photos + swipe posts; no Reel copies, no hashtags, no "Comment CODES"). A Telegram failure never touches the main post. Key = GitHub Secret + .env `TELEGRAM_BOT_TOKEN`. Workflow "FMM Telegram codes" (by hand) sends the working-codes list.
- **Telegram link** on nabilaraf41.github.io and the codes page. The codes page repo is public, edit `codespage.py`, not index.html.
- **Telegram link everywhere else:** Instagram bio text, Facebook Page Links, YouTube channel links. First channel post is live (4 working codes); swipe + single photo tested in a private chat with the bot. Fixed: the manual codes workflow failed once because it loaded the Facebook settings first. NOT possible: posting to the Instagram channel "FMM 📌" (phone app only), so the owner shares codes there himself; a clickable Telegram link in the Instagram profile is also phone app only.
- **Codes page made compact (owner: "too much zoomed"):** same address, smaller logo / text / cards, all 5 codes on one phone screen, two columns on a computer, every link visible without opening menus. No new website was made: nabilaraf41.github.io (30 Oct) only got a Telegram link and was left as it is; its privacy + terms pages stay.
- **One website for fans (owner):** only nabilaraf41.github.io/fmm-codes is shared. The plain nabilaraf41.github.io page is NOT deleted: Google's YouTube upload app uses its home + privacy pages. Never give anyone its link.
- **Website features picked (owner):** list in docs/WEBSITE_PLAN.md, first 20 on Wed 6 Jan, the other 19 on Wed 13 Jan (47-50 added). NOT built now (low credits this week). Card checker's name tag now points to the codes page.
- **Not done:** no new Instagram DMs or follows (pause until 9 Jan); no slot, group or partner dropped.

## 30 Dec 2026
- **Start + All + GRP:** every post since 29 Dec 4 PM is there on the right platforms, 10 post types test-build fine, cloud chain healthy. Defender vote in 30 groups, Beckenbauer stop game in 6 video groups.
- **Plan table (BU):** it showed the normal 10 PM post on days when a finished pack Short takes that slot. Now it shows the pack Short (`weekplan.py`). Only the table was wrong, posting was right.
- **Numbers:** IG 4,139, FB 3,743, YT 2,510 (passed 2,500). Last 8 days: YT 158,590, IG 159,436, FB 317 views. Stop games lead again (median 3,996 YT / 2,361 IG). First pack Short (Draft D): 1,299 YT / 1,767 IG after 24 h, about the 10 PM median (1,446 / 1,574).
- **New Instagram partner (owner, 30 Dec):** eafc.uzbekistan (458 followers, Reels ~210-575 views, already follows us) asked to collab. Request accepted + answered, added to `rotate`. Not followed back until 9 Jan.
- **CMT (10:20 PM):** YouTube 9 of 9 answered (1 by hand) and the new ones hearted, Facebook 0 new. Instagram comments stay off until 2 Jan.
- **GRP picker fixed** (`fmm/grp.js`): "Add groups" also offers groups the Page has not joined; the helper took about 10 of those a day, so 10 joined groups got nothing since 28 Dec. Now it ticks only names in `content/fb_groups.json` (`S.ok`). 31 Dec: post to the missed 10 first. Fresh counts + reactions of 30 groups saved (`stats` 2026-12-30).
- **YouTube money (Studio, data to 25 Dec):** 2,515 subs, 442k of 10M qualified Shorts views, 3 of 4,000 hours. YouTube Help: from 1 Feb 2027 new channels need 20M or 8,000 h, and Shorts ads only pay in months with 10M qualified views in 90 days. Fan funding stays at 3M views or 3,000 h (Studio does not offer it to us so far). So long videos matter more than before.
- **NOT done on purpose:** no slot or format dropped (stop-game slots are judged 6 Jan, pack Shorts 3 Jan), no new Instagram DMs or follows, no partner messages before 9 Jan.

## 29 Dec 2026
- **Stop games: challenge text** (owner idea): bottom line takes turns between a dare ("99% FAIL ON THE FIRST TRY" + 4 others, one per game) and "STOP WHEN THEY MATCH"; dare is on screen first (`motion.DARES`). From the 1 AM game on 30 Dec. 99% is a hook, not a measured number. Judge 5 Jan: stop-game medians vs 22-29 Dec.
- **Cloud:** a run hung 38 min in "Install", so Draft D long was 33 min late (8:33 PM). Install now has time limits + 3 tries; if it still fails, the next run starts at once.
- **CMT:** 11 YouTube replies, Facebook 0 waiting, Instagram paused until 2 Jan.
- **No 6-hour upload gap any more** (owner DM): 28 Dec had nothing between 4 PM and 10 PM, because the 7 PM slot was dropped on 23 Dec and 8 PM only has a post on Thursday or with a long video. New: 7 PM stop game (best format, not the old weak Top 10) on every day without an 8 PM post, FB + IG + YT (`ytextra.night_window` "eve"). Longest planned gap is now 4 h; `python -m fmm.ytextra` tests 30 days. Monitor emails after 5 h without a YouTube upload (`MAX_GAP`, installed in Apps Script). Judge 5 Jan: 7 PM stop game vs the old 7 PM median (1,122 YT / 1,654 IG).
- **349-draft long video** (all 4 recordings, 7:20) uploaded for Sunday 3 Jan, 8 PM (`ready.LONGS`). `packvideo all` joins the recordings.
- **GRP:** left wing vote in 30 groups, Osimhen stop game in 6 video groups. Left 2 groups: 645870458909218 (0 published, 5 declined) and 1165940324425169 (no post box for our Page). 30 groups stay; no new ones joined.
- **Not done on purpose:** no partner dropped (IG numbers need the 9 Jan restart first); no new Instagram DMs or follows.
- **Pack videos: "Let us go" -> a real "LET'S GO!" shout** (owner, 10 PM). The Flow clip `baines` spells it out, so it is never used again. Now: `p_044` LET'S GO, `p_046` / `01_shocked` NO WAY, `p_042` ARE YOU KIDDING ME; ATB louder, game sound drops while he shouts (`packvideo.VOX`, `duck`). Re-uploaded: Draft C long + Short, Winter Sale Short, Capricorn Short, 349 long. Draft D long (8 PM) and Draft D Short (10:02 PM) were already out with the old voice; posted sound can't be changed.
- **IShowSpeed study** (his FC Mobile pack opening, style only, never his voice or face): begs before every pack ("come on, come on, please"), shouts each clue as it appears (nation, club, then the name 5 times and the OVR), complains at once about a repeat ("same guy, bro"), never silent. Rule is in docs/CREATOR_PLAYBOOK.md; next pack video gets new Google Flow clips made that way (after the 9 Jan credit reset; the ~82 left are for TOTY).
- **Emails / DMs:** accepted 2 collabs from Devansh GAMER (free 20 drafts 8,118 views, Top 5 strikers) and replied. Monitor alert "C. Ronaldo shows a goalkeeper" = false alarm (yellow Al Nassr shirt).
- **RECHECK27 (fake code):** Instagram photo (124 likes) archived, can be restored. Instagram Reel Dhcxtc7zlNg + Facebook Reel 2138814346759359 deleted for good (owner: "Delete both"), both links checked dead. Owner confirmed: base44 sign-in was the owner, Maguire Drive files done, owner clears drive E:.

## 28 Dec 2026, 11:50 PM (pack Shorts longer and calmer)
- Owner: the draft Shorts are too short and skip the openings too fast. All 4 re-cut and replaced on the release: Draft D 38 -> 46 s, Draft C 28 -> 43 s, Capricorn 23 -> 37 s, Winter Sale 22 -> 37 s. Every row now stays about 1.2 s or more, 3-card picks 2.5 s, more flag / position suspense.
- Our 298-video sample, Shorts with a pack count in the title, median views: under 25 s 774k (17), 25-40 s 289k (7), 40-60 s 945k (15), 60 s+ 1.2M (16). Small groups, big channels: a hint, not proof.
- NOT done: going past 50 s now. Judge after the 4 Shorts (3 Jan) with views and average % watched.

## 28 Dec 2026, 11:15 PM (CMT + fake code found)
- CMT by hand: YouTube 7 answered, Facebook 0 waiting. Instagram has about 79 unanswered, NOT sent: the pause after the 26 Dec lock runs until 2 Jan.
- RECHECK27 (posted 27 Dec, 5 PM on IG, FB, YT) was the source site's own test entry (reward "x"), never worked, now gone from the site. Codes without a real reward text are no longer posted (fmm/codes.py). YouTube video 0jOkoPExd4k set to private (owner: yes, hide it); Instagram + Facebook posts are the owner's to archive.
- Replies on code posts now fit (not working / how to redeem / it worked) instead of "Solid pick" (fmm/cmt.py).

## 28 Dec 2026, 11 PM (3 more pack Shorts + 1 long built and scheduled; song removed)
- Owner: "do all the work left". Built from the 3 new recordings with the ATB clips we already had (0 Flow credits):
  - Wed 30 Dec 8 PM long + 10 PM Short: Draft C, 130 drafts, Shearer in the last pack. Thu 31 Dec 10 PM Short: Winter Sale, pick 1 of 3 (Vitinha / Debast / Wood). Sat 2 Jan 10 PM Short: Capricorn, Jose Sa in the last pack.
- TOTY concepts moved to make room: Icons 30 Dec -> 16 Jan, Madrid 31 Dec -> 17 Jan, Barcelona 2 Jan -> 19 Jan (they still stop by themselves when TOTY is out).
- FOUND: the recordings carry the game's menu song (licensed music, copyright claim risk). `python -m fmm.packvideo <rec> clean` keeps only the pack animation sounds. Draft D (29 Dec) was rendered again without the song and replaced on the release before it posts.
- Code: settings per recording moved to fmm/packrec.py (d, c, s, a); packvideo + packthumb take the recording as first word. Covers can hide the card behind a "?".
- Judge pack Shorts after these 4 against the 10 PM median (1,446 YT / 1,574 IG); long ones against ~48 views on 5 Jan.

## 28 Dec 2026, late night (3 new recordings studied, nothing built yet)
- Now in Drive (FMM CLIPS), no face, landscape. Event timers were read on 28 Dec:
  - Winter Wonders Draft C (file says 100x, it is 13 x 10 = 130 drafts, 2:02, ends in 3 days): James Rodriguez 122 twice (openings 6 and 10), Shearer 123 in the LAST opening with 43 drafts still left to the guarantee. No Ginola 124. Best story, most urgent.
  - Stellar Capricorn (7 x 10 = 70 drafts, 1:09, ends in 24 days): Jose Sa 123 only in the last opening (he was 10 from the guarantee), best before it 121 (Blas, Durosinmi). No Vidic 124, no Vardy 123.
  - Winter Sale Special Draft A (39 drafts, 41/80 to 80/80, 2:21, refreshes in 3 days): pick 1 of 3 each time; last pick Vitinha / Debast / Wood, all 122, he took Debast. Weak pulls, slow menus: "which one would you take?" Short at most, no long video.
- Maguire long videos: 4 different files, each live on YouTube and Facebook (never Instagram). Owner deletes the Drive files himself; Claude does not touch them.

## 28 Dec 2026, 10:15 PM (stats, pack videos scheduled)
- Owner asked for CR7's face as the permanent host: NOT done (a fake of a real person; YouTube / Meta remove celebrity fakes, risk for monetization). CR7 stays in cards, stats and Prime edits.
- Pack videos scheduled (owner: add both in a good slot): long Tue 29 Dec 8 PM (YT + FB), Short Tue 29 Dec 10 PM (all three), so the Short's description links the long one. New fmm/ready.py: finished PC videos sit on the GitHub release "ready-videos", REELS take a dated slot, LONGS post from their hour. Missing file -> the slot's normal post.
- TOTY France concept moved from 29 Dec 10 PM to 15 Jan 10 PM. "DAY n/365" pill removed from pack videos (covered ATB's head). Short descriptions say "Full video:" now.
- STATS, medians YT / IG views, posts older than 24 h: since 23 Dec 10 AM 4,618 / 2,443, 4 AM 3,466 / 2,471, 1 AM 2,763 (YT only), 1 PM 1,837 / 2,238, 7 AM 1,075 / 2,146, 4 PM 1,542 / 1,610, 10 PM 1,446 / 1,574, 8 PM 1,001 / 1,656 (Thursday only). Formats since 19 Dec: weakest legends (492 / 1,861).
- No slot dropped: 10 PM is last of the daily ones, but only 4 to 6 percent behind 4 PM and 7 AM on 7 posts. It is the slot the pack Shorts take. Judge again with 3 pack Shorts.
- Draft C recording: NOT in the FMM CLIPS folder and not in this Drive account (checked 10 PM).

## 28 Dec 2026, night (pack videos, 10 PM)
- Coursera Plus: cancelled by email confirmation 9:29 PM, nothing will be charged.
- Owner rule: Google Flow only with the saved ATB character (the 25 Dec face-photo pictures did not match him).
- Flow: 7 ATB pack clips (goal line + 6 reactions) with the character, 70 credits; about 82 left until 9 Jan (keep for TOTY).
- BUILT, NOT POSTED (waiting for the owner's OK): draft_short.mp4 (38 s, 9:16) and draft_long.mp4 (1:46, 16:9) from his 110-draft recording, ATB reacting, drafts counter, best-pull tracker, 2 thumbnails. Code: fmm/packvideo.py, fmm/packthumb.py; captions: docs/PACK_CAPTIONS.md. Files are in output/pack100 (PC only).
- Owner wants long AND Short, although the study advised against long pack videos: judge the long one after 7 days against ~48 views (old long median).

## 28 Dec 2026 (pack opening study + GRP + Start + All, 8 PM)
- Owner: pack-opening videos come back (they were off since 11 Dec, median ~1,250 YT with repeated clips). His first recording is in Drive: "100x Drafts Pack Opening | Winter Wonders Draft D" (1:47, landscape, no face, 11 x 10 = 110 drafts: 2 Baines 123, 4 De Gea 122, no Hyypia 124). Nothing built or posted yet: waiting for his OK on the format. The event ended "in 6 days" when he recorded it.
- Study: 298 videos collected, 60 studied (cover + 3 frames + numbers), 4 opened in the player. Findings in docs/CREATOR_PLAYBOOK.md. Long version not recommended: long pack videos get 0.21 views per subscriber, Shorts 3.07.
- FIXED: Sunday's 4 PM post said "SET 2004 vs MAN UNITED 2008": the caption cleaner changed "arsenal" to "set" (fmm/vendor/slop.json). Entry removed, self-test added, all 454 player / team names checked. The old post is still wrong online (not edited).
- FIXED: GRP helper records the groups BEFORE it presses Post. Today "STILL OPEN" had posted anyway, so 9 groups got the vote twice (two captions; not deleted). The pane must show the Facebook tab and needs small screenshots, or the group list never loads.
- GRP: TOTY right wing vote (Yamal / Raphinha / Messi) in 55 groups, Rodri stop game in the 6 video groups. No GRP / Start on 27 Dec.
- GRPS: fb_groups.json stats 2026-12-28. fcmobilevn declined 7 of 7 and Nepal (645870458909218) 4 of 5; 1165940324425169 nothing. "FC mobile 2025" is fine now (4). Leave + replace on 29 Dec.
- IG partners: theeliteelastico (0 of 32 since 25 Dec) and joyanta_67 (0 of 24) out of the rotation. Left: eafc_jacobek08, __elite.fcm__, elite_fc.02 (kept by the owner, 2 of 30). No new ones before 9 Jan.
- CYCLE: all 7 invites on the Milinkovic-Savic Short (9,369 views) still pending. New: NALAN FC, FARDIN FC, Devansh on the Kvaratskhelia and Musiala Shorts (6 invites). No emails sent, partner sheet not updated. No partner or shop reply in Gmail.
- STATS: YT 2,430 (+50 since 26 Dec), 2,016,821 views; IG 4,130 (+47); FB 3,743. 7-day YT medians: stop game 3,222, 1 AM stop 2,759, formation 2,301, Top 10 1,769, shard guide 1,669, TOTY / choose 1,050. VSA formation: 2,190 YT.

## 26 Dec 2026 (GRP + All + Start, 2:20 AM)
- INSTAGRAM LOCKED @fc_fmm ("Confirm you're human"), about 2:35 AM, right after Claude followed and messaged 2 creators (hanzamafiafc, thexbyren); 5 more had gone out the night before. The API is blocked too, so nothing posts to Instagram until the owner does the check. YouTube + Facebook go on. Brake: auto comment replies on Instagram 0 (cmt.yml) until 2 Jan, no cold DMs or follows until 9 Jan, then 2 a day.
- UNLOCKED: owner did the check, API + inbox work again at 4:03 AM; no post was due during the lock. The message to thexbyren did not arrive (no chat): do not resend before 9 Jan. The brake stays.
- CHK: all 14 posts since 25 Dec 1 AM went out. Test builds fine: TOTY striker vote, Card vs real life, TOTY midfield concept, attacks, shard guide, legends, front three, Top 10, podium.
- STATS: YT 2,350 (+31 in a day), IG 4,079, FB 3,742. First results: H2H formation YT 1,712 / IG 1,998 in 13 h; Prime Messi 964 / 1,478 in 10 h (VS median 720 YT); TOTY concept 1,006 / 1,444 in 4 h. Speed Dribbler Top 10 made 13,573 on IG. 7-day YT medians: stop game 2,536, formation 1,712, statrank 1,671, choose 1,029. Best hours 4 AM 2,916 and 10 AM 2,833, weakest daily slot 7 AM 975.
- IG partners: goat_editv, dfx_eafc, greyfcm out of the rotation (accepted 0 of their last invites since 22 Dec; they took places from the 4 who accept). joyanta_67 in (liked our message, no written yes).
- RADAR: "Prime ..." edits again (Messi 2.9M, Neymar 1.4M, Del Piero 966k), Top 5 skill moves 119x, F2P team with 30k shards 719k, TOTY defenders 405k.
- GRP: "Not nominated!" vote (Hakimi / Valverde / Neymar) in 58 of 58 groups; H2H formation Reel in the 6 video groups.
- NEW from the RADAR: "Best team for your shards" Reel (15,000 / 30,000 / 60,000), Fri 1 Jan 1 PM in place of that day's Shard Guide (fmm/formation.py BUDGET, prices from FC Mobile Forum). Judge on 3 Jan against the Shard Guide median (1,830 YT).
- Shard prices: backup file refreshed (3,338 cards; 0 of 3,148 old prices changed in 16 days), now valid 30 days.
- YouTube collabs: the invites on the Milinkovic-Savic and Buffon Shorts are all still pending, so no new ones until CYCLE on 28 Dec. SPON: no shop reply in Gmail.
- TOTY concepts: right wing (29 Dec) and France (7 Jan) swapped: Monday's right-wing vote has the same three names.
- NOT done: no slot moved (7 AM is weak on YouTube but had the best Instagram post), no group left.

## 26 Dec 2026, evening (GRP + All, 8:40 PM)
- CHK: every post since 4 AM is on all its platforms, no night posts or fallbacks; new code FOOTBALLDAY posted 7:05 PM. All post types and the plan to 31 Dec build.
- FIXED on the PC only: a git merge had broken content/card_stats.json (the cloud copy was fine). Cause: weekplan / dry builds change content files; restore them BEFORE pulling.
- First results: Card vs real life YT 1,349 / IG 1,914 in 4.5 h (4 PM median 1,442 / 1,561); TOTY striker vote 980 / 1,770 in 13.5 h (7 AM median 1,006 / 1,428); H2H formation 2,066 / 2,041 after 31 h; TOTY attack concept 1,202 / 1,526. Kvaratskhelia stop 3,027 / 2,188.
- STATS: YT 2,380 (+30 since 2 AM), IG 4,083, FB 3,742. Speed Dribbler Top 10 is at 14,455 on IG.
- GRP, second round of the day (owner asked): TOTY midfielder vote (Vitinha / Bellingham / Pedri) in 58 groups, Kvaratskhelia stop game in the 6 video groups. Next round 27 Dec evening.
- IG partners, posts since 25 Dec 7 AM: eafc_jacobek08 18 of 18, __elite.fcm__ 11 of 18, elite_fc.02 2 of 15, theeliteelastico 0 of 16, joyanta_67 0 of 8 (invited since today, never said yes). Nobody dropped yet: judge again Sun 27 Dec with STATS + IG.
- NOT done: no new Instagram follows or messages (pause until 9 Jan); no slot or format changed, the new formats have one post each.

## 25 Dec 2026 (every shortcut + TOTY + Flow)
- TOTY votes ready (owner: YES): `fmm/toty.py`, 9 react-to-pick photo + Reel votes. 26 Dec ST, 28 Dec RW and 4 PM "Not nominated!" (Hakimi / Valverde / Neymar), 30 Dec CB, 31 Dec CM, 2 Jan LW, 4 Jan GK and 4 PM LB, 6 Jan CDM (7 AM unless said). They take that slot's normal post and stop by themselves. Nominees checked on games.gg, unplayed.gg, fifplay. EA's vote closes 8 Jan, 11:59 PM BDT. EA has NOT announced the TOTY start date: never claim one.
- FIX: ATB's voice was cut at 6 s; about 40 of 137 clips lost their last word(s). Now the whole line plays once (`atb.secs`, used by all three Reel builders).
- Flow (new project "Dec 25"): 17 clips wired or saved: Prime edit (3), Card vs real life (2), stop game (4), TOTY (8, of which toty_out / toty_xi / toty_save wait for the TOTY release). 3 new faces on photo posts, 6 new ATB photos. Rejected: takes with a sportswear logo, fake subtitles or mumbling.
- Prime + Card vs real life use their own voice lines (were oldcards / legendvs).
- STATS: YT 2,310, IG 4,064, FB 3,742. YT views a day 15.1k (22) -> 22.8k (23) -> 23.4k (24 Dec). Best hours, YT median 17-24 Dec: 10 AM 3,636, 4 AM 2,888, 1 AM 2,548, 10 PM 2,086; weakest 8 PM 960 (Thursday only). Countries 17-23 Dec: US 13.4%, Indonesia 8.9%, India 8.4%, Vietnam 4.4%, Bangladesh 4.0%, Brazil 2.2%, UK 1.7% (28 days: India 15.5%, US 15.3%, UK 2.1%, Brazil 1.7%). No hour moved.
- Open question: the 22 Dec 10 PM stop game made 9,247 views, the week's best, one day before that slot was dropped. One post only; compare on 6 Jan before bringing it back.
- YouTube collabs: 21 invites (NALAN FC, FARDIN FC, Devansh, TazEAFC, ADDON_FCM, delete-fc, GreyFCM) on Milinkovic-Savic, Buffon, Rooney stops. The 30 invites of 23 Dec are all still pending. Sheet updated.
- Instagram: collab text to nalanfire_fc + joyanta_67. fidelisfc7 can't be messaged. hatedsurvivorsfcm (said no on 17 Dec) was still in rotate: removed. goat_editv's 2nd turn went to __elite.fcm__ (73%). dfx_eafc, goat_editv, greyfcm accepted nothing since 22 Dec: watch.
- CMT: YT 7/7, IG 20 of 27 (safety cap, cloud does the rest); 63 YouTube comments hearted.
- GRP: "TOTY striker?" vote in 58 groups, Milinkovic-Savic video in the 6 video groups. GRPS saved (stats_25dec); 4 groups at 0 approved, judge 29 Dec.
- SPON: no shop replied (Gmail, Instagram, Page inbox).
- Later the same night: 2 fan DMs answered (owner: send both); collab text to guizindoeafc (Brazil, 32K) and himshotgaming (24K): 5 of 5 daily messages used. No new clips or edit entries: Prime has 8 weeks, Card vs real life 5 weeks; ~220 Flow credits kept for the TOTY release. Emails to FARDIN FC (8 invites waiting) and NALAN FC (3); Devansh was told on 23 Dec, the other ~30 got theirs on 22 Dec, so no second mail.
- 27 tags on every post (owner): one place, `captions.tag27` (FB, IG, YT text), plus YouTube titles end with #fcmobile #fc27 #eafc27. Never write 26 again.
- Formation Reels (owner: "it always works"; his 87k Short was one): `fmm/formation.py`, countdown 3 -> 1 on a pitch with real cards. H2H 25 Dec 1 PM (4-2-3-1 Wide, 4-2-2-2, 4-3-3 Holding), VSA 27 Dec 1 PM (4-2-4, 4-2-1-3, 4-1-2-1-2 Narrow), Manager Mode 29 Dec 1 PM (4-3-3 Attack, 4-1-2-1-2 Narrow, 4-4-1-1). They replace that day's Shard Guide. FC Forum has a Manager Mode tactic guide but NO H2H / VSA ranking, so those two come from this season's creators + SportsDunia; VSA evidence is thin.
- TOTY 27 every day (owner): 19 concept posts at 10 PM, 25 Dec - 14 Jan (`CONCEPTS` in fmm/toty.py), instead of the stat Top 10; Mondays keep Front Three (two votes that day). Last year's official TOTY design + this season's nominees, "FMM CONCEPT" on every card, caption says 126 OVR is not confirmed. They stop by themselves when a TOTY27 card is in the card list. Research: 6-second TOTY concept Shorts make 200-375k views.
- TOTY release day: new-player drop gets its own title, cover and voice; normal new-card drops now use the new-card voice line (was a general one).
- FIX (my own bug from this night): playing ATB's whole voice line cut about half of the animated Reels at 8 s, so the ending was lost. Caught in tests; every Short posted since 10 Dec has its full length. Voice and picture are now two inputs (atb.box, reel.make_reel, pack Reel).
- Start calendar cleaned, HANDOVER has a 25 Dec status, docs/RECORDING_SCRIPT.md is optional gameplay for the owner.
- NOT done: no hour moved, no group left, no bulk emails, no long video.

## 23 Dec 2026 (START ALL: every shortcut)
- MONITOR: the live Apps Script still had the old 17:00 slot (last saved 16 Dec), so it mailed "17:00 post MISSED" every day. Changed to 16, saved and checked after a reload: same text as MONITOR.gs now.
- YouTube collabs: 30 invites on 5 Shorts (Totti stop, Top 10 RW, Vanderson stop, Pirlo stop, Vidic stop), 6 each: TazEAFC, ADDON_FCM, delete-fc, FARDIN FC, Devansh GAMER, GreyFCM. NEW active: NALAN FC (56.5K) on the Modric Short, next to FARDIN FC and Devansh. We joined Devansh's Winter Wonders Short.
- Emails: COSTE FC said no (never write again). Samrat FC only does paid collabs (answered: no budget, no more invites). Devansh answered. Sheet updated.
- Instagram: partner texts delivered to fcmuniverse, kgamesfc, flash.eafc, legas1710. fc_mobile_boy blocked ("Not everyone can message this profile"). firsthalffcmobile + mahamudfc skipped: they got our text on 11 Nov.
- GRP: Best RW vote (Bale / Gerrard / Figo) to 50 groups (5 batches); Rooney 124 stop game to the 6 video groups. FC Mobile Viet Nam (652K) gives the Page no post box; FC mobile 2025 + FC MOBILE Arab-27 not reached yet; Brazil + Indonesia requests show 0 posts.
- Instagram upload refusals: tested unpublished uploads with a small file, a big file and by link. About 2 of 3 fail whatever the file, so it is Instagram's side. No code change: main Reels get up to 15 tries.
- `statrank` builds nothing outside its 31-day series: the series is over and the schedule already falls back to the plain Top 10. Not a bug.
- SPON (owner said send): tried as the Page to Jubaly + Voucher BD, both "Couldn't send". The Page cannot start these chats, which is why the 5 Dec Facebook pitches never arrived. Stopped after 2; no public email on the 8 shops' sites. Only way: the owner writes to them (WhatsApp / site chat). Don't retry from the Page.
- LOW VIEWS scan (Studio, 24 Nov - 21 Dec): 637.0k views, 258.9k engaged; 55.5% stayed / 44.5% swiped; 89.4% new viewers, 0.0% regular; 1.0% of watch time from subscribers; Shorts feed 89.5%, search 9.5%. Weekly median 2,037 (W48) -> 1,302 (W51). Last 35 days: 9-12 s median 1,725, 13-20 s 997; Sunday 1,097, Monday 2,070; "Can you stop on" = 97 of 293 Shorts.
- YPP (Studio Earn, data to 17 Dec): 2,257 subs, 384k of 10M qualified Shorts views, 2 of 4,000 qualified hours. From 1 Feb 2027 new applicants need 20M or 8,000 h. Risk: YouTube refuses channels that look templated.
- NOT done: no mass emails (next CYCLE 25 Dec).

### Low-views fixes (owner approved 23 Dec)
- Stop games 4 -> 3 a day: he guessed the Brazilian one was weakest; it is not. Median YT 12-21 Dec without the 19-21 Dec slump: 1 AM 5,530 (2 posts), 4 AM Brazil 4,335 (2), 10 AM 2,210, 10 PM 1,863. So 10 PM went, Brazil stays (small samples: re-check 6 Jan).
- 7 PM slot dropped. 10 PM now: Mon Front Three, other days stat Top 10 (`POPULAR`, 15 days away from the 7 AM list). 7 posts a day, 8 on Thursday (box reveal).
- 3 flops in a row = format dropped (`growth.flops`, weekly Tue; flop = under half the views of posts within a day; may retry after 45 days; replaced by the stat Top 10). Today: nothing dropped.
- VS + Legend duels 12 s -> 9.5 s, first round falls after 0.5 s (was 1.9 s).
- Stop games: famous Brazilians before new unknown ones; the other two were already famous-only.
- MONITOR.gs slots 7, 13, 16, 22.
- NOT done: weekly series (owner: tried before, failed); Prime edit instead of a stop game and the rest of the 12-job list (not answered yet).

## 22 Dec 2026

### All + stats study
- FIX: Instagram collab invites failed ("Invalid user id") because elite_fc.710 is now __elite.fcm__. Name updated; a renamed / hidden partner is now dropped by itself instead of killing the whole invite.
- FIX: Instagram's server refuses about half of all Reel uploads at random (~34 s timeout; tested 9 unpublished uploads, file does not matter). Now 5 tries inside each of the 3 rounds. Lost on IG before the fix: vs 20 Dec, choose + stopgame 21 Dec, shardguide Reel 22 Dec.
- YouTube: most Shorts from 19 Dec 4 PM to 21 Dec 7 AM got 9-312 views, back to 1,100-2,000 from 21 Dec 10 AM. No restriction shown by the API; cause unknown. 19 Dec had the most uploads of any day (11).
- GRP: Best LW vote to 40 groups; Totti stop game only to the 6 groups that publish videos (new "video_groups" in fb_groups.json; the other 4 of the old top 10 leave videos pending).
- CYCLE: TazEAFC / ADDON_FCM / DELETE FC still pending. Sparrow (42K YT) answered "DM me at Instagram", but Instagram blocked our DM ("Not everyone can message this profile"): NOT delivered.
- NOT done: schedule and formats unchanged (waiting for the owner's yes); no group left.

### 22 Dec, later (owner's yes after the stats study)
- DROPPED: the 8 PM extra (shard cost, leaks); only Thursday's 8 PM green-screen reveal stays. Codes and new-player drops still go out.
- DROPPED: long videos (~48 views; replaces the older "keep long videos" rule), father vs son, hidden gem, pick one of 3. Guess, "worth it", pack and ATB meme were already off. The weekly growth loop can no longer bring dropped formats back.
- Instagram partners dropped: tazeafc, fc_highlightss. hatedsurvivorsfcm stays held automatically.
- Facebook: left Fc Mobile Arabs, EA SPORTS FC Mobile Community (eafcmobile), FC MOBILE 26 LATINO AMERICA, EA SPORTS FC MOBILE Arabic Community.
- New Instagram partners: DM shown as sent to ggs_playz + felpz_eafc (both followed). redax_fcm: not delivered ("Not everyone can message this profile"). nalanfire_fc: followed, chat did not open. _ind_insane already got the collab text earlier (seen, no reply): not sent again. Add to collaborators.json "rotate" only after a yes.
- NOT done: no more DMs today (max 5 a day after the 12 Dec suspension). The queued Ballon d'Or leak will not post.

### 22 Dec 2026 (afternoon: "do all also the emails")
- YouTube collabs: 40 invites on 4 fresh Shorts (Modrić, Xavi, Sócrates, De Bruyne; 10 each) incl. 7 new channels (Fidelis FC, NALAN FC, Gamer Guy, MANNANX, FC MOBILE ZONE + Ronit, GreyFCM re-invited). 37 emails from ligadobd with the accept link, no bounce in the first 30 min. SnaKenBlackZer0 + iLoveRocky said no: never write again.
- Active now: FARDIN FC (108K, accepted within minutes), Devansh GAMER, GreyFCM (plus Jacob, Newcomer from 4 Dec). The earlier "only 2 accepted" was out of date. Sheet updated (52 rows + 10 new).
- The email says "reply no and I will not write again": keep that promise. Next follow-up at the earliest at the next CYCLE, only for people who answered.
- SPON: no shop replied (Gmail, Instagram, Page inbox). The Page's chats with A2Z and Gamekharido are EMPTY: the 5 Dec Facebook pitches are not in the Page inbox. Not re-sent, owner decides.
- FB groups: joined EA SPORTS FC ✅, FC Mobile Nepal, FC Mobile Việt Nam (652K), FC mobile 2025, FC MOBILE Arab-27; requested EA FC 26 MOBILE BRASIL + EA SPORTS FC MOBILE INDONESIA (private). Ea Sports FC Mobile Community (537K, private) was already joined but missing from the list. Tip: a "Pending admin approval: N posts" banner on a group we are not in = tried before, never approved, skip it.
- New formats, owner said yes: "Prime ..." edit (type `prime`, Fri 4 PM, first 25 Dec = Messi, 8 players) and "Card vs real life" (type `real`, Sat 4 PM, first 26 Dec = Henry / Ronaldinho / Maradona, 5 sets). Code: fmm/edits.py, old pictures in assets/prime. They REPLACE one VS (Fri) and one legend duel (Sat), so the number of posts stays the same. Judge after 3 weeks against stop games.
- Instagram upload fix (5 tries) first live test, 4 PM VS Reel: refused twice, posted on try 3 (FB + IG + YT all ok); its trial Reel was refused 4 times, posted on try 5, the last one. Instagram still refuses many first uploads: if a Reel goes missing again, look for the cause, not only more tries.
- Emails: FARDIN FC + Devansh GAMER accepted, both answered. Devansh invited us on his Winter Wonders Short, but Studio shows "No new requests yet": asked him to press Save; accept it when it appears (link in his 22 Dec mail).

## 19 Dec 2026
- Flow (owner's brother's site, member.trendintools.com, Ultra, 5 credits a clip): 37 new ATB clips from the owner's real photo + desk photo, every line checked by whisper. In assets/atb_flow/v2_*.mp4 and wired in fmm/atb.py VOICE: podium, vs, legendvs, choose, top 10, stop game, shard guide/cost, code, new card, review, pack, worth, event, gem. ~205 of 45,000 credits used.
- NOT wired yet (wait for their moment): TOTY lines (toty_coming/pick/predict, utoty_vote/reveal), christmas_gift, newyear_team, follow_1/follow_part2/sub_1, ubsl_decide/ubsl_comment. toty_pack failed to render, skipped.
- Two clips read the scene description aloud instead of the line: deleted and redone. Clips are not downloadable without the site login; saved through a local receiver on the PC (no files posted from the PC).

- Owner: "generate many many photos and videos". +40 more voiced lines (all whisper-checked, 100%), wired for stop game (now 14 lines), top 10, choose, vs, legends, podium, shards, code, new card, review, pack, worth, event, gem, ATB meme. +40 ATB expression photos (10 moods x4: thumbs up, phone amazed, arms crossed, facepalm, celebrate, thinking, angry, pointing, laughing, shocked) in assets/atb_photos, NOT wired into covers yet. Credits left ~44,200.
- Owner "Yes, add to covers": 10 new ATB face cutouts (assets/atb/thumb_*.png, long-video covers now rotate 13 faces) + 10 new round badges (assets/atb_face/badge_2*, photo posts + Reel covers rotate 18). No code change: both folders are globbed.
- Gave the owner his face photo + a formal-dress prompt (no FMM) for his university project: output/atb_formal_prompt.md.

## 18 Dec 2026
- IG partner replies: tazeafc "No", hatedsurvivorsfcm "No collabs" -> dropped from IG rotate (tazeafc stays a YouTube partner). fc_highlightss "yes" -> keep (never held). No reply yet: fcthunder_ea, newcomer_fm, delete_fc, aftab.fc, hamza.dzn_ (drop on 19 Dec if still silent).
- GRP 18 Dec: "Best striker?" vote (van Basten / Ronaldo / Torres) in ~50 groups (5 batches); 10 PM Varane stop game video in the top 10 (Argentina + LATINOAMERICA now in top 10).
- New format: Top 3 podium (brand.post_podium, owner's DM idea from fc_highlightss). Owner said yes: posts Mon + Wed + Sat 7 AM instead of that day's Top 10; position rotates daily (ST, CB, CAM, LW, GK, CDM, RW, CM, LB, RB), top 3 confirmed cards by OVR.
- Noticed: an auto DM "Hi, <name> It's Nefa (Admin) ... nabilaraf41.github.io/fmm-codes" goes out from @fc_fmm to partners. Owner set it up himself (Instagram automated reply for everyone); Claude handles creators/partners only. Leave it.
- PC internet DNS was down ~7:30 PM; fixed by owner.

## 17 Dec 2026
- Instagram collab: @royalty_fc_ added, invited on 1 post a day = the daily Top 10 carousel (weakest daily post). `content/collaborators.json` → `prefer`.
- NOT done: weekly repost of top Shorts. Repeats killed views in Nov (Ronaldinho x6 → 8 views); stays removed (11 Dec rule).
- Post times on a 3-hour grid (BDT): 1 AM UK stop game, 4 AM Brazil stop game, 7 AM Top 10, 10 AM US stop game, 1 PM weekly special, 4 PM Choose 1 / duels (was 5 PM), 7 PM Top 10, 10 PM stop game. Was 12:10 / 5 / 7 / 8 AM clustered. Long video stays 11 PM. Extras (ATB meme, leaks) still slot in between.
- Facebook gets every Reel again, same as Instagram / YouTube (cap 9 a day, was 3 of chosen types). Reason: at 3 a day FB still got only 0-20 views, so the limit didn't help.
- FIX: the 4 PM change broke a self-check in run_cloud.py, so every cloud run crashed from 2:37 AM to ~8:30 AM BDT on 17 Dec (missed 4 AM Brazil stop game; 7 AM Top 10 caught up). Test fixed, extras now only ~8 PM (EXTRA_HOURS = (20,)) so they don't break the 3-hour grid. Lesson: run the run_cloud self-checks after any slot change.
- Week plan (BU) shows the new night times (1 AM, 4 AM, 10 AM US).
- Winter Wonders (WW27) confirmed (FC Mobile Forum cards + creators' YouTube titles). One-off 10 AM post today: "Is Winter Wonders worth it?" (Milinkovic-Savic 124, Oblak, Pulisic, De Bruyne, Dorgu; verdict WORTH IT). Today's 10 AM US stop game is skipped for it. New: featured.json force can add a one-off slot (e.g. "2026-12-17-1000": "worth:WW27").
- GRP 17 Dec: "Best Winter card?" vote (Milinkovic-Savic / Oblak / Pulisic) in 40 groups (4 batches, English), Endrick stop game video in the top 10 groups.
- DROPPED: group captions per language. Add groups picks the 9 groups itself, so a Bangla caption would land in Thai / LATAM groups too; doing it right means posting group by group (4x the work). English for all.
- Thursday 7 AM = "Choose 1: which player will you take?" from 122+ cards (owner). Thu 4 PM Choose 1 became a legend duel (no repeat the same day).
- 24 Dec: review the 3-hour grid with STATS (per hour + country) and propose changes.
- GRPS 17 Dec: counted 16 groups never counted before (fb_groups.json stats 2026-12-17). No group left: the newest joined ~13 Dec, too early to judge; review again Mon 21 Dec.
- Instagram DM sent 9:15 AM to 8 weak collab partners (owner said send now, despite the 19 Dec DM pause): "still up for collabs? accept the next one, or we stop the invites". Check replies 18 + 19 Dec; no reply by 19 Dec = drop.
- Group judging moved to Tue 22 Dec (owner): leave weak groups, join new, update fb_groups.json.
- Tue 22 Dec also: per-type accept check (groups: photo vs video; IG partners: per post type) so each gets only what they accept (owner).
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

## Before 16 Dec 2026 (from the code history, one line per change)

### 2026-12-15
- Memory: ligadobd storage is fine
- Pick one: readable names and real OVRs; no doubled CODES line; monitor reads the full caption
- Group stats 15 Dec, CAM vote; fewer and slower Instagram replies after the 12 Dec suspension
- Goal finder: wait and retry when Gemini is busy

### 2026-12-14
- Top 10: same group name on picture and title; monitor notes
- Monitor: Gemini watches every long video and emails a review; note when long videos stop
- Goal finder: only the models that passed the test
- Gemini finds goals in long videos; Sunday cheap beasts Shard Guide; drop wrong forum prices
- GRP: photo is always a vote, reusable posting helper

### 2026-12-13
- CMT: one command answers YouTube, Instagram and Facebook comments

### 2026-12-12
- Start includes CMT on 13, 15, 17 Dec, then Tue/Thu/Sun
- CMT: reply to everyone, squad answer
- Fix one reply line
- 40 more YouTube subscribe hooks: dare, challenge, revenge, pride
- CMT shortcut: reply to and heart every unanswered YouTube comment of 14 days
- Every stop game goes into the Can you stop on him playlist
- Memory: YouTube reply hooks
- YouTube replies: stop-game winners get the 10 subscribe hooks in turn, never a second reply
- Start shortcut: daily 7:30 PM jobs by date, everything open due by 17 Dec
- More superstar duels (CR7 vs Neymar next), goalkeeper duels, MSN vs BBC, Shard Guide twice a week, fewer plain Top 10s
- Top 10: one card per player, printed position must match, always 10 cards; day pill above the logo
- Week plan: show the real slots (no pack / recap, night stop games, reveal)
- Green screen: save state after posting (KeyError would have reposted it)
- Extras only at 10:00, 15:00, 20:00; green screen: create output folder (never posted before)
- Fewer posts: drop 10:00 + 15:00 stop games, green screen Thursday only
- Brazilian stop game in the US/Brazil evening, 15:00 back (FB+IG), night guard allows planned windows
- Country timing: long video 23:00, stop game for UK/Europe evening, monitor allows planned night posts
- Fix US-evening stop game: own 05:00-06:19 BDT window, no 10:00 catch-up
- Memory notes: owner exams/to-do, spike lesson, GRPS shortcut
- Day pill top-left (stopped covering photo titles), Top 10 only cards of that position

### 2026-12-11
- FB groups: left 14 with 0 approved
- GRPS shortcut: group stats split from GRP
- Short titles with hashtags, long keyword tags, All without YT/CYCLE/SPON
- Add All shortcut
- spike fixes 11 Dec
- Spike fixes: no repeat stop games, 6 AM US stop game, legend duels, drop weak formats, named long videos
- FB groups: left 5 weakest, joined 21
- Add GreyFCM collab partner
- Replies by hand 11 Dec

### 2026-12-09
- SAVE 9 Dec: memory notes
- Post with FMM Publisher (Live app) token; FB DM bot keeps Poster token
- Collab outreach sent (9 Dec)
- 16 new YouTube collab invites (9 Dec)
- Turn off ATB meme + Tuesday teaser (lowest performers, owner 9 Dec)
- series numbers start: stop game 31, shard guide 5
- Numbered series: stop game #N + nightly 10 PM line, Shard Guide part N + next-part line
- ubsl on 10 Dec 13:00 (LW)
- New post type: Use 1 Bench 1 Sell 1 Loan 1 (2x2, photo+Reel, FB photo); replaces 'worth' in rotation
- Shorter replies ending in a question; Comment CODES keyword for DMs
- Handover: YT invites left for 10 Dec
- Choose 1 = react-to-pick (3 newest cards of a position) + photo on FB too
- Green-screen meme Reels (32 templates, rotating; Thu box reveal) + new Drive clips folder
- stop_queue + van Basten (trending)
- FB: only winning Reel types, max 3/day (reach fell to 2-8 views at 6-9 posts/day)
- stop_queue: Ronaldinho, R9, Zidane, Messi
- Stop-game queue (featured.json stop_queue): owner picks next stop games

### 2026-12-07
- Group review back to 13 Dec
- FB group stats 7 Dec
- 7 new FB groups, review 10 Dec
- GRP: group by group, check previous post status first

### 2026-12-06
- Gems Reel IG redo keyed on the post log (state flag got overwritten)
- redo gems Reel on Instagram only
- Full-video Reel: IG-safe encode (30 fps, 8M cap) + IG-only redo; gems Reel queued for GRP
- GRP: no links, comment-hook captions, stats each run; 6 Dec log
- Post 'free'/'full' Drive videos whole: long (YT+FB) + vertical Reel (FB+IG+YT), calm ATB facecam
- 15:00 stop game on FB+IG+YT (2 a day everywhere); Ronaldinho fresh stop game weekly; new card order daily
- Codes: keep dashed codes whole; 3+ new codes -> one list post (was 14 posts, 11 YT uploads)
- Stop game title: full name (Hamza Choudhury)
- SPON shortcut: check and reply to sponsor shops

### 2026-12-05
- CYCLE = whole collab job in one command
- Fit long names in Reel headlines; CYCLE shortcut; post-and-ghost rules

### 2026-12-04
- Memory notes (4 Dec)
- Repost winning stop games (10K+ YouTube views, 3-14 days old) once with a new title
- Stop games: 56 world-famous stars, 2 extras a day (10:00 + 15:00) famous only
- ATB meme before the stop-game extra (was blocked 2 days); trial Reels for carousel, VS and Choose Reels
- Trial Reels back on (owner 4 Dec)
- Nightly views email; monitor: no false alarms from cut captions

### 2026-12-03
- Numbered VS series: Tue + Fri 17:00 (instead of Choose 1)
- Fix poster syntax
- Facebook: no comment bait, no repeated caption; RADAR 3 Dec
- Follower pill never covers a title; carousel Reel from the clean slide; code check retries a timeout
- No weird times: extras spaced 40+ min, nothing at night, codes from 07:00; bad titles never upload
- Tool: password-locked secrets backup
- Monitor: fallback Gemini models when one is busy
- Monitor: Facebook views alert + copy-to-Claude box
- Stop game: named card always big on the left, so any YouTube frame shows him
- ATB: 27 new Flow clips, one line per post format
- Workflow: post one stop game now
- Memory: new published Meta app
- Token tool: fix pattern
- Token tool: read a local gitignored file
- Token tool: wait for the clipboard
- Token tool: read the clipboard
- Tool: make the Page token for the published app
- Privacy policy for the FMM Poster app (needed to take it out of Development mode)
- Memory: Flow recipe and clip list

### 2026-12-02
- MONITOR.gs: Apps Script + Gemini watchdog, emails only on problems; posts log their caption
- Stop game: named player at YouTube's measured frames + in every frame, clear of badge; guess answer told once, never a title
- Reposts count toward the 1 extra a day limit (they ran hourly)
- Photo Reels: bigger post (ATB clip cropped to 470), clear of the sub badge in every frame (pulse 2%)
- Photo Reels end above the sub badge (hints were hidden under it)
- Stop game: TARGET LOCKED brackets on the target card (idea: @tonistelk locked-on)
- Flow rule: phone held sideways like gaming
- Guess answer goes at the end of the next caption, never the title/first line
- Flow plan batch 2: 30 more clips (48 total)
- Flow plan for 19 Dec: 18 ATB clips (one per format, calm, looping) + 6 photos
- 3 Dec: 1 YouTube extra a day (was 3); every Reel loops (no fades, no progress bar); stop game first 0.4 s = named player
- Stop game = seamless loop Reel: no intro, no music fade, no progress bar; frame 0 = named player
- Stop game: 1.5 s YOUR TARGET intro (not 3 s), then the spin
- Stop game: named player fills the first 3 s (YT app list frame ~1 s in showed another card)
- Stop game: named player fills the 1st second (Shorts shelf frame); redo 16 stop games from 28 Nov everywhere at the same slots
- IG watchdog: last 2 posts missed IG -> post without collab until it works
- Old card database: 323 renders FIFA Mobile 17-20 (PC) + index; dead hosts remapped
- Old card battles twice a week (Wed + Sun 20:30)
- Legend 2018 vs 2026 star VS posts (9), queued in old card battles; old card archive downloader
- Old card battles: VS badge between cards
- Old card battles: CR7 Madrid vs Juve + 2018 vs now (Messi, Mbappe, Kane, Modric), Wed 20:30 own slot
- Family concept: 5 pairs (CR7, Messi, Zidane, Maldini, Dinho), one per Saturday; unbuildable card skips
- CR7 vs CR7 JR silhouette concept: own slot Sat 20:30, 6 s Reel, FMM CONCEPT label
- HANDOVER + CHK: IG outage note, CHK checks every platform id
- savestate: number lists (collab counts) are replaced, never unioned
- Fix: IG posting broken since 27 Nov (collab stats list crash); collab errors never block a post

### 2026-11-30
- Photo Reels: post image ends at IG safe line (y 1650), ATB clip unchanged
- Stop game text inside IG safe box (measured from ekkobuild ratio Reel)
- Design playbook: Reel safe zones + 3:4 grid crop; ekkobuild study note
- Audio 4 dB quieter (-18 LUFS), ATB voice no boost: viewers said too loud
- Stop game: 36 famous-first cards (never empty), faster 0.11 s switch
- ATB auto: different NO player each meme
- Week plan extras line matches current extras
- Weekly Tue-night check (followers, IG collab %, RADAR) in report; Guess = 14 s Reel Wed+Sat 17:00; auto ATB memes; clean.py warning
- 30 Nov stats: Choose 1 Reel 6 s, goal Reels off, Mon 19:00 Front Three
- Codex handover: AGENTS.md points to full chat history, IG/RADAR shortcuts; memory sync
- Remind owner of shortcuts in every reply
- Owner shortcut RADAR: weekly FC Mobile outlier Shorts -> patterns -> 5 original ideas (free, YouTube API)

### 2026-11-26
- 5 new verified goal Reels from the 16 Nov matches: Kaka hat-trick, Rummenigge, Olise, Rice, Best goal vote
- Docs: evening slot is 22:00
- Evening slot 21:00 -> 22:00 BDT (slot research 26 Nov: niche uploads at 22-24 get 1.49x, our 21:00 was the weakest)
- SAVE 26 Nov: memory notes
- STATS 26 Nov: goal/special, shard cost, teaser, legends photos -> Reel only (photo copies 200-1,300 views vs Reels 1-7K)
- CHK fix: stop game now finds all new 122-124 cards of the week (built missing images; was only top 24 with images) and never repeats a player
- Ponytail ultra in every chat (owner)
- Covers redesigned from the 16 most-viewed FC Mobile Shorts: bright moment / green pitch, coloured aura on the card, short title, max 2-word name, no arrows; HUD cropped
- Goal Reel covers: remove the false hard-coded '3 GOALS IN ONE GAME' line (title only, like top Shorts); Nico Williams cover replaced on YT + FB
- Stop game: every new 122-124 card of the week first (shared by 21:00 + YouTube extras), then famous; weekly report compares new vs famous

### 2026-11-24
- Sub badge: milestone step grows with the channel (500 / 1K / 10K / 100K)
- Milestone badge on every post (owner design, approved 26 Nov): '1,499 BE THE 1,500TH!' arrow to Subscribe on Reels; followers pill on photos/carousels
- clips state
- Handover for any agent (Codex/Antigravity): AGENTS.md + GEMINI.md point to CLAUDE.md; status 25 Nov; owner clips g5/g6; ig skills
- SAVE: memory notes backup
- collab prefs for front three
- Stats update 24 Nov: Tuesday Front Three replaces Best XI by stat; 3 YouTube-only stop-game Shorts a day
- savestate keeps collab config + stats from cloud runs
- not_visible partners
- CHK fixes: missed slot posts before an early one (07:00 Top 10 was lost); IG collab: drop + remember 'User not visible' partners instead of losing the whole invite
- Weekly Tuesday 'Guess who's coming?': EA's teaser read from @easfcmobile via business discovery, FMM frame, photo + Reel (the day's extra)

### 2026-11-23
- Stop game: + national heroes of top-paying YouTube countries (Pulisic, Cahill, Davies, Kane, Muller, Shaqiri, Laudrup, Cruyff, Odegaard)
- elite_fc.02 preferred on Reels
- Stop game: owner's famous order (CR7, Messi, Neymar, Yamal, Vini, Haaland, Zlatan, Ronaldinho, Zidane, Hamza, Chhetri) then 3 new cards, repeat; Hamza/Chhetri from FC Mobile Forum

### 2026-11-22
- Owner shortcuts: YT (YouTube invites by hand), CHK, STATS, SAVE
- Google Flow prompt sheet (from YouMind library study)
- Thursday 15:00: new players' shard cost post (photo + Reel), the day's one extra
- Codes: remove unused YouTube check
- Unblock RZPROBE
- Codes: FC Mobile Forum alone is enough (owner: RZPROBE was a real Vietnam code); no YouTube check, no word filter
- Check-all fixes: goal Reels and specials alternate days; no shared player in Sunday Who-wins pairs
- Reject RZPROBE test code
- Codes: never post an unconfirmed code (2+ other YouTube channels must mention it); block test entries (RZPROBE posted by mistake 22 Nov)
- Partner YouTube handles from Instagram bios
- YouTube mentions: handles read from partners' Instagram bios; D.E.L.E.T.E F.C (27K) joins the big rotation
- YouTube handles of partners
- YouTube: @mention partners with YouTube channels on every Short (no collab API exists)
- YouTube push for 10M Shorts views: 2 YT-only stop-game Shorts a day (10:00, 15:00) within API quota; collab invites on stop game
- newcomer_fm only on carousels + Top 10/new-card photos (what he accepts)
- newcomer_fm always invited
- Collabs: 'keep' list never held; newcomer_fm on every post (owner 22 Nov)
- Restore aftab.fc photo-only collab rule
- Collab stats refresh 22 Nov (accept/pending)
- Collabs: track pending/accepted per partner; hold partners who ignore invites (5+ pending no accept, or <15% after 10)
- Top 10 as IG carousel (list + 3 card slides) + 7 s Reel; Best goal vote Reel from verified goals, per-goal scorer card
- Upgrade (22 Nov): 1 extra post/day 10-22h, Top 10 Reels 7 s + star names, stop game nightly, carousels (+Reel) for Back Four/Best Attack, Sun Legends vs Legends, throttled stats
- Upgrade plan draft (data + 17 competitor channels)

### 2026-11-21
- BU text matches the 22 Nov plan
- Post less, better (22 Nov stats): trial copy Reels off; choose/versus/xi as Reel only
- Update report 22 Nov: stats + recommendations
- Attack post Wed+Sat, back four Mon+Thu (2 a week each); 10-post plan tables
- Goal Reels back: scoreboard-verified goals (Nico Williams, Dembele x2), scorer from in-game pop-up, max 1 a day
- Attack post: 30 famous trios, no repeats for 10 weeks; 10-week plan table for both formats
- Mon 13:00: 'Build your back four' (defenders x shard prices + budget)
- Sat 13:00: 'Which one is the best attack?' (3 famous trios as FC Mobile cards, comment 1/2/3)

### 2026-11-19
- Playbook: goal + fail Shorts study (138 Shorts)
- Pause all gameplay clip/goal Reels (owner 19 Nov); slots fall back to card formats

### 2026-11-18
- Clip Reels only from short owner-cut goal clips (<=40 s); full recordings gave whistle moments, not goals
- CR7 real ages Reel (21-25, free-licence photos, credited)

### 2026-11-16
- Collab partner: addon_fcm
- Fri 13:00: weekly Shard Guide carousel (3 tiers x 6 cards, Forum prices); Forum-only price fallback; weekplan labels
- Tue 13:00: Best XI by a stat on the pitch (Pace/Dribbling/Shooting/Physical/Defending/Passing, weekly); aftab.fc invited on photos only
- Guess clue: HEROES spelling
- Guess the player: extra clue (country / club from other versions, else the card's event)
- Pitch XI keeps the 'Best Budget XI' title that fits (long title overflowed the logo); Icon Top 10 header says ICONS
- Pitch design can show a stat label per card (Strongest XI by stat); remove hands-on-head photo badge (looked bald)
- 16 country hero concept cards (125, FMM CONCEPT) queued after the CR7/ATB specials
- Handover: custom cards + special queue
- Custom FMM concept cards (cardmaker) + 5 special posts queued: CR7 x Portugal 2003-2026 timeline, 130 Ronaldo tribute, 130 ATB mascot, follower-card call-out, 125 Hamza Bangladesh Hero
- CR7 tribute Reel: every Cristiano card 116 -> 122 (he retired from Portugal); goal/special Reels up to 2 a day
- YouTube: auto playlists per post type + comment replies on Shorts (active after re-login with force-ssl scope)
- Bug sweep: duplicate-post guard, no stale reposts, stop DM retry spam; collabs + elite_fc.02, dfx_eafc
- Playbook: watch-hours playlist + compilation plan
- Month-end recap = long searchable compilation (up to 60 Reels, ~10 min, year in title) for watch hours
- Top 10 PlayStyle lists (Trickster, Finisher, Speed Dribbler, Finesse, Power Shot, Accelerator) in 07:00 rotation; shard-guide study
- Fresh card stats cache
- Top 10 / Cheap XI never fall back to a VS post under their label: card stats cached on every fetch (45 days), XI reuses last lineup when prices are down, fallbacks labelled as their real type
- Long videos newest first (Kaka today); YPP-by-31-Dec plan with channel stats
- Collabs: + elite_fc.710
- Collabs v2: up to 5 per post (fallback 3), invite partners by what they accept per post type, weekly stats refresh
- Collabs: + hamza.dzn_ (agreed)
- Handover: goal Reels workflow, auto-save hook
- Goal Reels from owner-confirmed goals: Ronaldinho hat-trick (33 s, 3 goals, ATB goal voice); cloud posts one a day
- Collabs: double turns for top 3 acceptors; low acceptors reviewed 23 Nov
- Cheap Beast H2H Lineup on Wed + Sun; 'BU' schedule command (today -> next Thursday); fix 07:00 Top 10 repeat

### 2026-11-15
- Study: reliable goal detection from H2H videos (scoreboard change + scorer reveal), 5/5 goals found
- Leak post: NEW ICONS & HEROES coming soon (owner approved FC Mobile Forum as single source); list layout for players without card art
- No Reels from H2H videos (owner); + fcthunder_ea collab; stop-game keeps correct name; Icon & Heroes leak pending 2nd source

### 2026-11-13
- Flash the stop-game target once per loop
- Show the named player in stop-game Reels
- Restore scheduled publication timing
- Restore the standard FMM workflow queue
- Allow one immediate November 13 cloud run
- Publish the November 13 evening slot early
- Allow saved rival cards in stop-game Reels

### 2026-11-12
- Every Reel: ATB's voice with a line that fits the post type (73 clips transcribed), light music under it
- Collabs: + delete_fc in rotation
- Collabs: newcomer_fm on the post kinds he accepts (Top 10 + new-card review photos), rotating elsewhere; + aftab.fc
- Collabs: + aftab.fc in rotation
- Backup cron every hour (was every 2 h): a failed chain start is caught within the hour
- Handbook: self-chaining hourly runs
- Hourly workflow restarts itself ~55 min after each run (self-chain), so no slot is ever skipped; cron + Apps Script stay as backup
- Collabs: + eafc_jacobek08, goat_editv; rotate partners every post so all get invited daily

### 2026-11-11
- Collabs: + fc_bangladesh_402 in rotation
- Handbook: where local secrets live and how to restore cloud secrets
- Handbook: repo is public now (free Actions minutes); never commit secrets
- Collabs: + fc_highlightss in rotation; never invite partners on the stop-game wrong-name Reel
- Collabs: newcomer_fm on every post, 3 smaller pages rotate (2 per day)
- Collabs: + theeliteelastico, tazeafc; 'Go' startup instructions for any new Claude; handover + memory backup
- Collab: invite newcomer_fm on every Instagram post
- Instagram collab invites on every post/Reel (content/collaborators.json, max 3, rotating; fallback without)
- Handover + memory backup: stop-game, recaps, research (11 Nov)
- Stop-game: this week's new cards first (old star's name + new card, then reverse), Fri + Sat 21:00 after the Thursday drop; rival loop after
- Stop-game: reverse of every rival pair after the first 10 (18 posts per cycle)
- Stop-game: 10 rival pairs in rotation (one per post), other cards never show the day's pair
- Stop-game Reel twist (owner): title names Messi, the card is CR7 (and the reverse next day) to spark comments
- New Reel: 'Can you stop on <star>?' card game (9 s loop, ticks, 3 chances); replaces skipped weak 21:00 Reel slots
- Playbook: top FC Mobile short-form study 11 Nov
- Remove phone notifications (owner doesn't want them): ntfy alerts and FB-group share list
- Handover: 11 Nov additions
- Recap long videos: Sunday Top 5 of the week + month-end Best of (top 10), our best Reels re-cut 16:9 with countdown tags, YT + FB
- Trial Reel hook tests on Top 10 and Cheap XI (3 rotating hooks each, non-followers only)
- Phone alerts (ntfy): failures from every hourly run + 21:30 FB-group share list of the day's 2 best posts; Top 10 'Part N' + Icon label; 07:00 Brazil line + #FCMobileBrasil

### 2026-11-10
- Remove hands-on-head ATB clip (looked bald); repost the 'Comment 🙌' codes post once, its DMs left to ManyChat
- Playbook: Meta audit (audience Brazil #1, FB views come from groups, DM works)
- Every post: '📩 Comment 🙌 and I'll DM you every working code' in the caption + as first comment (IG/FB); fmm.dm answers it
- Handover: DM bot replaces ManyChat
- Own ManyChat: comment 🙌/code on a 'Comment 🙌' post -> private DM with the codes page + public 'Sent you a DM'; evergreen codes post published once from the cloud
- Handover: IG replies on
- Instagram comment replies on (token already has instagram_manage_comments); never reply to promo/spam comments
- Top 10: numbered (#N), sub-stat lists (Agility, Balance, Finishing, Curve, Sprint, Long shots) and Icon-only lists at 07:00
- 07:00 becomes a 2nd daily Top 10 (popular stat lists); review stats photo dropped (under 100 views)
- Drop hands-on-head thumbnail face (hair lost in cutout, looked bald)
- Playbook: long-video + pack-opening title/thumbnail study, Day N/365 rule
- ATB reaction cutouts for long-video thumbnails
- Long videos: face-50% thumbnail (ATB reaction cutouts) + OVR/player/goals title; every post gets a DAY N/365 series label

### 2026-11-09
- Code captions point to the pinned 'comment 🙌' post (ManyChat DMs the codes page)
- Playbook: keyword-DM caption pattern (Comment 🙌), evergreen codes post
- Codes page moved to its own public repo (self-updating, no token); handover note
- Reels: kinetic clip title (fade + rise) and 3 punch-zoom pulses on photo Reels (motion-reel study)
- Public codes page: latest 5 codes + copy buttons, rebuilt every codes check, published to a GitHub Pages repo (PAGES_REPO/PAGES_TOKEN secrets)
- Playbook: FB groups work (99 likes/37 comments vs Page 0-2), daily group routine
- Top 10 back to the 3-4-3 card grid (owner prefers it over #1 hero + rows)

### 2026-11-08
- Design playbook: open-source techniques in use
- Open-source-inspired finish: photos get bloom + vignette + fine grain (easy-pil/filmgrainer ideas, numpy), every Reel gets a gold progress bar (shortsmith idea, ffmpeg)
- Design upgrades: Top 10 #1 hero + rows, versus split + giant VS, Budget XI big cards, decluttered review with verdict stamp, ATB safe zone kept free (Top 4, Choose 1, versus, review)
- Design playbook (Canva refs + review of our 13 formats), linked from CLAUDE.md
- Memory: PC-posting incident 8 Nov
- run_cloud refuses to run outside GitHub Actions (a PC run posted the 8 Nov leak by mistake)
- Leak posted 8 Nov 15:12 (from PC by mistake): mark done so the cloud doesn't repost
- Skip a weak Reel slot (07:00/21:00) when there's no clip, pack, EA-logic or strong new card; photo slots never skip
- Long videos as a series ('FMM H2H #N: …'), every Short links the newest full match, Monday report lists long-video views
- Payoff in frame 0: review, clip and pack Reels open on their cover (verdict / goal / final card + ATB face) for 0.7 s; clip title moved below the ATB box
- Short reaction titles: Budget XI / Top 10 / Choose 1 / versus / gem / pack first lines = player or topic + emoji, details on line 2; YT adds '| FC Mobile' only to short titles
- clips.peaks: one highlight per 45 s (3-20), the part missing from the last commit
- Gameplay Reels: player + moment titles (KANE FREE KICK!!, caption/YT title 'Kane Free Kick💀🥶'), one highlight per 45 s (max 20)
- ATB guard everywhere: review/clip/EA Reels (atb.box), pack Reels, photo badge and long-video facecam stop instead of posting without ATB
- SWITCH_CHAT.md: every prompt for moving to a new chat or another Claude; fmm.export_chat saves chats to docs/history
- make_reel raises when no ATB clip (no Reel without ATB, nothing posts); assert test
- Creator playbook from 8 Nov research; CLAUDE.md points to it
- Handover: why 18:00 for long videos, queue.py shadowing; highlight goes to all 3 platforms
- New chats search the full text of earlier chats (docs/history, PC only, gitignored)
- Handover + memory backup for the next chat (8 Nov)
- Photo + Reel stay on all platforms; the Reel gets a shorter caption so the FB Page never shows the same text twice in a row
- Leaks/predictions: build unreleased cards (old render + new event bg), Week 4 Ballon d'Or prediction queued, posts 11:00 BDT
- All 3 platforms: retry IG 'Media ID not available', 2nd try for any failed platform, no double code Reel, match highlight to FB+YT too

### 2026-11-07
- ATB Meme: find cards in card_library too; first meme queued (Mbappé 120 vs 119)
- ATB Meme: NO/YES template with ATB (Flow images), queue in content/atb_meme.json, one a day at 15:00 BDT
- FB Reel cover: retry ~4 min while Facebook processes the upload (was 'object does not exist')

### 2026-11-06
- Facecam: fixed 60 fps output (VFR screen recordings made ffmpeg encode at 90000 fps and time out)
- Cloud: long video before the slot wait (100-min job limit); 1440p encode with veryfast
- Long videos post at 18:00 BDT (before the 20-23h BD/India peak; own data: 21:00 best)
- FMM gameplay look: sharpen + light contrast/colour on every gameplay video (goal, pack, long, highlight)
- Long videos in 1440p (sharper YouTube VP9 encode), facecam box 640x360
- Re-queue h2h3 long video with ATB
- Long videos: 'redo' re-posts a match (replaced the upload that had no ATB)
- EA-logic Reels get ATB with his voice (atb_ea pool); IG goal-highlight Reel from each long video
- Facecam: handle silent screen recordings (use ATB's voice track only)
- ATB: 37 new clips in ~30 real places (11 pack with voice, 26 review/EA-logic/hooks); shuffle unused clips so places mix
- Long video: goal times for h2h3, skip pack/replay files
- Long videos: also take full H2H recordings (name has h2h, >100 MB); title fallback
- ATB jersey Reel clips: 9 pack reactions with voice, 3 review clips (brightened)
- Long videos: 20 ATB facecam clips (12 calm loops, 4 goal, 4 concede), brightened, 640x360
- Long videos: ATB facecam bottom-left (calm loops + goal/concede reactions at studied goal times)
- Pack Reels: ATB pack-reaction clips with his voice, game audio kept, voice once over the opening
- ATB clips rotate: least-recently-used, newest batch first (no repeats until all 123 are used)
- Queue Bellingham pack Reel
- Pack Reels layout: ATB Flow clip big on top (40%), title under it, pack recording below
- Pack Reels: cover from the last second (card on screen); Bellingham cut 17.2-38
- Queue Mbappe pack Reel
- Pack Reels: no database card overlay (version may differ from the packed card)
- Pack Reels: exact per-video cuts (pack_trims.json): opening -> reveal -> pick -> final card
- Queue Bellingham for Instagram
- slots.yml: ig mode (re-post the built video to Instagram only)
- Pack title: ignore 'got' sentences
- slots build 'pack': manual pack-opening Reel any day
- Pack Reels: title from 'got <player>', cover from the reveal screen, ATB box low (never over the title)

### 2026-11-05
- Re-post Bellingham pack Reel (full reveal)
- Reaction videos: ATB clip boxed on pack and gameplay Reels too; pack Reels run to the end (never cut before the reveal)
- Never black covers: no fade-in on frame 0, cover image for every photo Reel and review Reel; ATB video boxed in every review Reel
- HyperFrames: FMM sting composition (logo + ATB badge), rendered asset
- ATB: 99 new reaction clips (landscape phone, glasses, brighter) in the Reels pool
- Reels: quieter music; ATB voice on clips whose line fits any post, music only otherwise
- Never post a photo without its Reel: make the Reel first; ffmpeg in manual post runs; reel-only mode
- ATB in review Reels (corner badge on every frame) and covers (real reaction instead of emoji)
- ATB assets ~20% brighter skin (owner rule: never look dark)
- ATB in every post: round face badge on photo posts, reaction clip on top of photo Reels

### 2026-11-04
- Hook learning loop: main Reel uses the best hook style, Trial Reel tests the least-tried one; Tuesday report picks the winner by Instagram views
- Trial Reels: manual graduation, so no duplicate in the feed
- Review Reel slots also post the stats review photo

### 2026-11-03
- Hook test: every review Reel also goes to Instagram as a Trial Reel with a different first line (auto-graduates if it wins)
- Plan: name the CR7 vs Messi post
- One-off CR7 vs Messi post (force 'goat'); card stats include detailed attributes
- Apps Script: write the weekly plan into the owner's Google Doc on Thursdays
- Weekly 7-day plan (Thursdays) for the owner's Google Doc; savestate keeps whole-file state (prices, card stats)
- Top 10 series uses all 601 120+ cards with stats (forum filter, saved from PC weekly); cleaner stat labels
- Top 10 by stat series at 19:00 (31 days from 3 Nov), stat value under each card
- Review Reels show the full stats review screen
- Report: posting-hour table, Facebook Reel views, Instagram likes even without insights permission
- Post exactly on slot time (start 70 min early, build, wait); new 17:00 daily Choose 1 (4 cards, 122+, one position, rotating DEF/ATT/MID)

### 2026-11-02
- Weekly report: Tuesday night, per-platform totals + top 5, Word file on the owner's PC
- Budget XI: a forced attack day starts a new team
- Shard price copy valid 8 days (refreshed weekly on Thursdays)
- Budget XI: one-off order via dated force 'xi:<part>'; this week Mon attack, Tue defence, Wed midfield, Thu XI
- Ignore the owner's copy of the music folder
- Copyright-safe music on every Reel: 14 YouTube Audio Library tracks (attribution not required)
- PC script: daily shard price refresh
- Budget XI weekly cycle at 13:00: Thu attack, Fri defence, Sat midfield, Sun XI, Mon all 4 as a swipe post; team picked Thursday
- Shard prices: cloud uses the PC's saved forum copy (forum refuses cloud servers), cross-checked live with fcmobilesquad
- Temporary network test
- 13:00 = Budget XI every day (3 parts + whole); 19:00 keeps the format rotation
- Budget XI posts in 3 parts (defence/midfield/attack) then the whole XI; dated force can swap photo formats
- Budget XI: Star Shards under 14k, prices cross-checked on fcmobileforum ShardIQ + fcmobilesquad, price pill per card, exact 4-3-3 positions

### 2026-11-01
- Restore guide
- Fix HANDOVER.md encoding
- Handover update + memory notes backup
- Versus: both cards 122+ OVR
- Versus: new card vs best card at the same exact position (old cards allowed), never mixed positions
- Evergreen Shorts study: player-name clip titles with emoji, #FIFAMobile #EAFC tags
- RkReddy findings: 8-15 s clip/pack Reels, reaction + number hooks and covers
- Photo Reels: 4K zoom source, gentler zoom, sharpen, higher bitrate
- Every photo post also goes out as a 10s zoom Reel/Short
- Review: clean playstyle names, 2 pills that fit
- Pack Reels: any Drive video with 'opening' in the name counts as a pack video
- Review photo: info grid (WF/SM/work rates/body), playstyles, key stats, short pros/cons, alternatives, rating meter
- Handover notes for the next chat
- One-off overrides keyed by date-slot (merge-save could never clear them; countdown would repeat daily)
- Replies: Instagram off until the comments permission is added; Facebook stays on
- savestate: push local commits even when state is unchanged
- savestate: keep local code commits (re-apply after syncing)
- Auto-reply to the 2 best comments per recent post (IG + FB)
- Captions: keep #FMM within the 5-hashtag limit
- Captions: humanizer + hook-first line + max 5 hashtags on every post (from instagram-agent-skill, MIT)

### 2026-10-31
- Handbook: save state via fmm.savestate
- State save merges with concurrent saves instead of failing (lost save caused a repeated code post)
- Odd Drive file names; pack builder takes a given video; bad-luck signature Reel posted
- Poster: platforms independent; never repost others when one fails
- Workflows check out latest main so queued runs see saved state
- Fix cloud state save (missing file aborted git add); record today's slots
- Retire raw recordings from auto goal clips
- Handbook: Google hourly backup trigger
- Google Apps Script backup trigger for the 2-hourly job
- Long videos: animated transitions, GOAL n/N labels, parallel fast rendering; score-style 16:9 cover
- Facebook long videos: chunked upload; best-of rerun posts Facebook only
- Long editor: render pieces separately then join (the single-graph version hung)
- Best-of long video as a cloud job
- Slots for Asia-first audience (07/13/19/21 BDT); long videos: 16:9 covers, SEO descriptions, titles under 60 chars; best-of long editor
- Long videos also to the Facebook Page (monetized, in-stream ads)
- Long YouTube videos from Drive 'long' files, one a day, for watch hours
- Weekly growth loop: Monday report and more of the best photo format, none of the worst
- Record R9 pack as used; handbook: pack-opening rule
- Pack-opening Reels on Thu/Sun 21:00 from Drive 'pack' videos (reuse oldest if none new); silent recordings use on-screen action for highlights
- Pack opening R9 posted by hand; mark clip used
- Align 2-hourly runs to slot times (07:05/13:05/21:05/01:05 BDT)
- Run every 2 hours; catch-up window 5h
- Handbook: hourly catch-up schedule
- One hourly job posts any due slot (catch-up within 3h); slots workflow manual-only; trends cached 3h
- Slots: plain run-name so schedules fire; post only a build from the last 60 min
- Weekly Top 10 per position from fcmobileforum top-20 (cross-checked, real cards); IG safe area and -14 LUFS from reel kit
- EA Logic Reels only when a new card is worse than an older version; library grows with each drop
- EA Sports Logic Reels (two versions of one player over a meme clip), card library, focus players first
- Stats comparison posts (1v1, top 4), pick-one react post, scorer card on clip Reels and covers
- Slots: dedupe forum cards, cross-check everywhere, real event names, varied battles
- Add project handbook for future sessions
- Cross-check every card's program against a second source (RenderZ or creators' YouTube) before posting
- Hold TOTW27 until a second source confirms it
- Reel slots review new cards (trending, then OVR); photo slots rotate 8 formats
- Slots focus on this week's cards; 07:00 opens with a this-week countdown; skip placeholder players
- Photo formats: Best Budget XI, Hidden Gem, Is the event worth it?, memes (7-format rotation)
- New-player drop alerts (Thu 07:15 BDT), more Reels per long video, Guess/Rate photo posts
- Check the clips inbox before every slot
- Inbox: use the shared clips folder by ID
- Gameplay clips: landscape to vertical Reels with highlights, replay, sfx and cover; Drive inbox for the 21:00 slot
- Cover layout: emoji off the OVR, logo top-left
- MrBeast-style Reel covers; set as thumbnail on IG, FB and YouTube
- Cloud card source: fcmobileforum.com players DB (RenderZ blocks cloud)
- Add PC scheduled-task wrapper for the RenderZ collector
- YouTube trend check before each slot; trending players featured first
- Slots fall back to collected cards; add PC collector for RenderZ
- Add RenderZ new-player watcher, FMM reviews, and 4 daily posting slots
- Add YouTube Shorts upload to poster and cloud run

### 2026-10-30
- FMM automation: post maker, reels, redeem-code watcher, Meta poster, cloud schedule

### 19 Dec (Start + All, afternoon)
- Dropped 5 silent IG partners (fcthunder_ea, newcomer_fm, delete_fc, aftab.fc, hamza.dzn_) from IG rotate/prefer/keep; YouTube map untouched (delete_fc stays a YT partner).
- GRP: "Best CB?" vote photo (Beckenbauer / Carvalho / Ferdinand) to ~50 groups in 5 batches; Modric 120 stop game video to the top 10 groups.
- CYCLE: TazEAFC, ADDON_FCM, delete-fc invited on the Mbappe vs Kane Short (ltN6mdjnQ5Y). No collab emails in ligadobd. Sheet not updated (no new replies); IG DMs not sent (no new cold DMs).
- NOT done: no posting from the PC; the DM chat had no new prompt.
