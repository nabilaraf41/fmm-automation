---
name: no-claude-coauthor
description: "Never add \"Co-Authored-By: Claude\" (or any Claude attribution) to commits or PRs for this owner"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 4682857a-92d4-4e2b-bbd7-25f7eddbd0e7
  modified: 2026-11-30T06:09:46.436Z
---

Never add `Co-Authored-By: Claude ...` or "Generated with Claude Code" lines to any commit or PR, in any repo.

**Why:** owner (30 Nov 2026) doesn't want Claude listed as a contributor on his GitHub repos.
**How to apply:** overrides the default attribution reminder; plain commit messages only.
