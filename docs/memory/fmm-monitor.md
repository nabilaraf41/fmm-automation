---
name: fmm-monitor
description: MONITOR.gs - Google Apps Script + Gemini watchdog that emails the owner only when a post goes wrong
metadata:
  type: project
---
2 Dec 2026: owner asked for problem alerts (replaces the earlier no-notifications wish, for failures only). MONITOR.gs runs every 15 min in a SEPARATE Apps Script project (the trigger project's setup() deletes triggers): missed/late slots, missing platform ids, night posts, >10 YT uploads a day, wrong YT titles, and Gemini (free API key, gemini-3.8-flash, /v1beta/interactions) watches each Short. Reads the public content/posted.json; needs no Meta/GitHub token.
**Why:** IG was silent for 4 days and nobody noticed.
**How to apply:** if slots, post types or limits change, update SLOTS / EXTRAS / MAX_YT in MONITOR.gs and tell the owner to paste it again. No PC tasks ([[fmm-no-scheduled-tasks]]). Not set up until the owner confirms the test email arrived.
