---
name: fmm-oldcards
description: Old FIFA Mobile 17-20 card database on the PC + old card battle series (Wed + Sun 20:30)
metadata:
  type: project
---
2 Dec 2026: old FIFA Mobile card art comes from the archived FIFARenderZ CDN (cdn-p2.frzdb.net/fifamobile/images/players_18/p<EAid>[_AS].png, backgrounds_18/..., clubLogos_18/<id>.png) and web.archive.org advanced_search JSON.
- Database: `python tools/oldcards_db.py` -> assets/oldcards/db/<player>/ (gitignored, PC only) + content/oldcards_db.json index. 53 players: owner's 2018-20 top 20 + Zlatan, Reus, Robben, Bale, Ramos + Madrid/Barca 2017-19 squads.
- Posts: `python -m fmm.oldcards make` renders battles into assets/oldcards/ + content/oldcards.json queue; cloud posts Wed + Sun 20:30 BDT as a 6 s Reel (own slot).
- Old cards show year + club only (old OVRs can't be cross-checked); check the kit matches the club label (Courtois FM18 = Chelsea).
Drive is read-only for us: owner drags the db folder into Drive himself. See [[fmm-cross-check]].
