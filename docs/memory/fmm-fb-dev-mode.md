---
name: fmm-fb-dev-mode
description: Why Facebook shows 0 views - the FMM Poster Meta app looks still in Development mode (posts only visible to app admins)
metadata:
  type: project
---
3 Dec 2026: Page status = no issues, Recommendations + Monetization active, yet every API Reel has 0 views. App FMM Poster (1955425172088307): 1 role, no privacy policy URL, DAU 0; Meta docs (App modes): data created in Development mode is seen only by role users, and becomes visible to others once Live. Not yet confirmed in the dashboard. Fix = owner: App settings > Basic > privacy URL https://github.com/nabilaraf41/fmm-automation/blob/main/PRIVACY.md, then App Mode Live. After that: check a Reel logged out, views per day (page_media_view).
FB Reels collaborators exist in the API: POST /{video_id}/collaborators?target_id={Page id}, max 10 invites/24 h, partner Page must accept. Needs partners' FB Page ids; add only after Live works.

**3 Dec:** old app could not be published (Publish greyed, ~14 use cases). New app FMM Publisher (1160808463072609) is Published; its never-expiring Page token is in secrets/publisher_page_token.txt (tools/new_page_token.py). Owner set it as GitHub META_PAGE_TOKEN. Old token = .env (rollback). Posting and FB views with it: to verify.

**3 Dec 21:00:** new app posts 2-19 views each (old 0-4): visible, not recommended. Nov peaks (21,869 views on 10 Nov) were the Page's group shares, video views were always 2-25/day. From now FB Reels have no "Comment 🙌" line/comment and a short caption (poster.fb_caption). Judge 5 Dec.

9 Dec 2026: SWITCHED. Cloud META_PAGE_TOKEN = FMM Publisher (Live, never-expiring Page token, secrets/publisher_page_token.txt). FB DM bot uses META_DM_TOKEN = old FMM Poster token (Publisher lacks pages_messaging). Rollback: gh secret set META_PAGE_TOKEN < secrets/new_page_token.txt. Watch next FB Reel views + any /videos upload error (Publisher lacks publish_video).
