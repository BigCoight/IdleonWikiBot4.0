---
task: architect
bump: minor
format: false
---
- `generated/exported/latest/` is committed and overwritten by each capture:
  one directory, and `git diff` on it is what the patch changed. Decision 141.
