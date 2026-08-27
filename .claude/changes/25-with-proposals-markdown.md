---
task: 25
bump: patch        # minor = new capability, patch = fix or refactor
format: false      # true if the shape of the exported data changed
---
- `logic --with-proposals` can now be combined with `--markdown`, on the
  maintainer's direct request -- it was refused outright in 4.27.0. Writing
  marked proposals into `generated/exported/<version>/logic/` now prints a
  `WARNING` naming the destination, since that is exactly what
  `archive capture` reads verbatim into a capture that can never be
  regenerated: regenerate without the flag before capturing, or a proposal is
  baked in for good.
