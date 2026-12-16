# FMM automation

[![FMM hourly](https://github.com/nabilaraf41/fmm-automation/actions/workflows/codes.yml/badge.svg)](https://github.com/nabilaraf41/fmm-automation/actions/workflows/codes.yml)
![Python](https://img.shields.io/badge/python-3.12-blue)
![Runs on](https://img.shields.io/badge/runs%20on-GitHub%20Actions-2088FF)
![Cost](https://img.shields.io/badge/cost-%240%2Fmonth-brightgreen)

The whole social media side of **FC Mobile Mania (FMM)**, an FC Mobile fan page, runs from this repo.
It makes Reels, photos and Shorts, and posts them to Facebook, Instagram and YouTube several times a day.
It runs on free GitHub Actions, so the PC can stay off.

![Posts made by this repo](docs/readme/posts.jpg)

*Real posts it made: a pack opening, a long-video cover, a leak prediction, a "then or now" carousel, a duel and a pick-one vote.*

## What it does

| | |
|---|---|
| **Posts on a schedule** | Top 10 lists, duels, pick-one votes, stop-the-clip games, reviews and shard guides at set times (Bangladesh time) |
| **Edits my gameplay** | Takes clips from a Google Drive folder, finds the loud moments, cuts them to vertical Reels with zoom, slow-mo replay, sound effects and a cover |
| **Long videos** | One full match a day on YouTube and Facebook, plus a goal-highlight Reel from the same match |
| **Redeem codes** | Checks for new FC Mobile codes every hour and posts them at once ([fmm-codes](https://github.com/nabilaraf41/fmm-codes)) |
| **New players** | Posts new card drops as soon as they appear, after a second source confirms them |
| **Comments** | Replies to new comments on all three platforms every 3 hours |
| **Learns each week** | Scores last week's posts by views, likes and comments, then posts more of what worked and less of what didn't |
| **Alerts** | Emails me when a post fails or a run is missed |

## How it works

```mermaid
flowchart LR
    A[GitHub Actions<br/>every hour] --> B{Slot due?}
    B -- yes --> C[Pick a format]
    C --> D[Get card data<br/>+ my Drive clips]
    D --> E[Build image / Reel<br/>Pillow + ffmpeg]
    E --> F[Post to FB, IG, YouTube]
    F --> G[Save state in content/]
    B -- no --> H[Codes + new players]
```

- **Never misses a slot:** GitHub's scheduler is sometimes late, so each run also posts anything due in the last 5 hours that wasn't posted yet. Every run starts the next one, and a Google Apps Script restarts the chain if it ever breaks.
- **Checks facts first:** a card or event is only posted when a second source confirms it (`slots.confirmed_only`).
- **Remembers what it did:** posted items, used clips and weekly scores live in `content/*.json`, committed back to the repo.

## Project layout

```
fmm/
  run_cloud.py   entry point for the hourly run
  slots.py       which post goes out when
  brand.py       photo templates, colours, fonts
  motion.py      animated Reels, transitions, sound effects
  clips.py       turns my gameplay clips into highlight Reels
  thumb.py       covers and thumbnails
  poster.py      Facebook / Instagram Graph API and YouTube upload
  codes.py       redeem code checker
  growth.py      weekly scores and format changes
.github/workflows/
  codes.yml      the hourly run
  cmt.yml        comment replies
  slots.yml      build or post one slot by hand
content/         state: what was posted, clips used, weekly report
assets/          fonts, logos, card art, sound effects
```

## Run it yourself

You need your own Facebook Page, Instagram business account and YouTube channel.

```
git clone https://github.com/nabilaraf41/fmm-automation
cd fmm-automation
pip install -r requirements.txt
```

Then add these as GitHub Actions secrets (Settings → Secrets → Actions): `META_PAGE_TOKEN`, `META_PAGE_ID`, `IG_USER_ID`, `META_APP_ID`, `META_APP_SECRET`, `YOUTUBE_TOKEN_JSON`, and `GEMINI_KEY` for finding goals in long videos. Step by step: [SETUP_GUIDE.md](SETUP_GUIDE.md).

Never commit these values. `.env` and `secrets/` are in `.gitignore` for that reason.

## Built with

Python · Pillow · ffmpeg · Meta Graph API · YouTube Data API · Google Drive API · Gemini API · GitHub Actions · Google Apps Script

## Follow the page

[Facebook](https://www.facebook.com/705738725948110) · [Instagram @fc_fmm](https://www.instagram.com/fc_fmm/) · [YouTube](https://www.youtube.com/channel/UCsM21u8fqgx6btOk7v06d0A)

Not affiliated with EA Sports. FC Mobile and all card art belong to their owners.
