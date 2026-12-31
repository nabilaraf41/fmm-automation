---
name: fmm-data-on-d
description: Pack work files and AI models live in D:\FMM Data since 31 Dec 2026; the old C: paths are links
metadata:
  type: project
---

31 Dec 2026, owner: fmm_packs, .rembg and .cache\huggingface were moved from C: to `D:\FMM Data`; the old C:\Users\Admin paths are junctions, so code needs no change.
**Why:** C: is nearly full. **How to apply:** put new big work files in D:\FMM Data, never on C:. Never delete a link's contents thinking it is a copy: it is the only one.
