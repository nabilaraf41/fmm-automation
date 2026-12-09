---
name: fmm-time-format
description: "Always write times to the owner in 12-hour AM/PM, Bangladesh time"
metadata:
  node_type: memory
  type: feedback
  originSessionId: fd031bbe-eab2-42b6-ba9e-fd167f7ffafc
  modified: 2026-12-09T16:22:19.206Z
---

Write every time for the owner as 12-hour AM/PM Bangladesh time (e.g. "7:00 PM BDT"), never 24-hour (owner, 9 Dec 2026).

**Why:** owner reads AM/PM; 24-hour times confused him.
**How to apply:** tables, plans, BU, schedules, reports. Code/config can stay 24-hour.
