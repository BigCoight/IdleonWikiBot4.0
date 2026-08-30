---
task: architect
bump: patch
format: false
---
- Added Task 44: the package narrates its own history where it should state its
  own behaviour. 6,808 comment lines carry 292 `decision N` references, 51 task
  numbers, 40 dates and 34 mentions of the maintainer.
- The constraint that makes it safe: **nothing is deleted until it exists
  somewhere else.** Several tried-and-failed facts live only in a docstring, and
  those are the highest-value lines in the codebase.
- `standards/coding_style.md` changes in the same task. Its current wording --
  *"a comment that records a rejected option is worth its lines"* -- is what
  wrote all 292, and leaving it means the narrative regrows.
