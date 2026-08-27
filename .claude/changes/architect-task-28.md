---
task: architect
bump: patch
format: false
---
- Added Task 28: engine identifiers leaking into the rendered logic (673 sites,
  most untracked by the residue count), and the mangled loop headers that make a
  rule unreadable even when every name in it is right (182 across 121 rules).
