---
name: fmm-grp-per-group
description: "GRP runs group by group - check previous post status, then post photo + video in that group, then next"
metadata:
  node_type: memory
  type: feedback
  originSessionId: fd031bbe-eab2-42b6-ba9e-fd167f7ffafc
  modified: 2026-12-07T04:36:00.693Z
---

Owner 7 Dec 2026: in GRP, open each group, check our previous posts there (accepted/pending/declined, reacts, comments), post the photo and the video in that group, then move to the next. No "Add groups" multi-group batches.

**Why:** the owner wants per-group acceptance checked on every visit, plus 2 posts per visit.
**How to apply:** log each group's status into content/fb_groups.json during the same pass; see [[fmm-fb-groups]].
