---
name: fmm-keep-long-videos
description: "22 Dec 2026: owner dropped the daily long videos (~48 views); replaces the old keep rule"
metadata:
  type: feedback
---
On 22 Dec 2026 the owner put long videos on the drop list (median ~48 YouTube views). They are off in fmm/run_cloud.py.
**Why:** almost no views. Before that he wanted them kept for watch hours, so the old "never suggest cutting" rule no longer holds.
**How to apply:** don't re-enable unless he asks (put `inbox.post_long()` back). See [[fmm-money-goal]], [[fmm-top-formats]].
