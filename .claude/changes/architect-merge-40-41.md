---
task: architect
bump: patch
format: false
---
- **Task 41 folds into Task 40** (decision 94). Both are cleanup and both move or
  rewrite `cli/`, `app/`, `tools/` and `logic/`; a rename colliding with an edit
  is the worst merge this repository can produce, so they could never have run in
  parallel. Three parts now, ordered layout -> CLI -> app, because the move is
  mechanical and doing it first means every later edit happens once.
- `context/decisions/logic.md` compacted, 65,341 -> 26,988 bytes. Chains that
  moved more than once are stated as chains -- 46 refined by 51, 163 corrected by
  Task 26 -- because the movement is the lesson.
