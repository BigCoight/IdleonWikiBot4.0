---
task: 49
bump: patch
format: false
---
- `logic --markdown` writes a fenced code block again, and the colour moved
  behind `--colour`. The pages are read as text as well as rendered, and a
  `<span style>` per token took the 57 of them from **644,135 characters to
  4,037,577** with the longest line going from **984 to 6,921** -- greppable to
  ungreppable. Measured both ways on 1.20c.
- The changelog keeps its spans unconditionally, because there the marking is
  the content and a fence renders none of it. The app is untouched: it has a
  stylesheet, so it draws every rule in its kinds at no cost to any file.

`_rules.json` is byte-identical between the two modes, so the flag cannot reach
the archive or the logic diff. Every pipeline caller -- `store/update.py`,
`store/rederive.py`, `cli/sweep.py` -- takes the default, so a capture is never
affected by it either.
