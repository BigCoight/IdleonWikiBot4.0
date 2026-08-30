---
task: architect
bump: patch
format: false
---
- Added Task 43: the first patch since the layout move, the CLI rules and the
  logic rewrites. Measured first -- the new build states `v1.20`, so Rule 3
  should name it `1.20c` with nothing typed, and the worker has an answer to be
  wrong against.
- Named the trap: every capture is `formatVersion 3` and the code is `5`, so
  this is decision 96's first real firing and a plain changelog will report
  Tasks 33 and 37's own rewrites as the game's.
- Task 42 gets a board row. It was raised and run without a brief, so the row is
  the only record it happened.
