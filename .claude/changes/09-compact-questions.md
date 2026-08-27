---
task: 9
bump: patch
format: false
---
- The developer question list is 245 lines, down from 630. The columns question
  was a heading and a numbered row per table and is now one bullet per table --
  51 tables on 51 lines, each naming the table and the positions in it that
  nothing names.
- Sampled values moved out of the public list and into the internal one, for
  both the unnamed columns and the ragged indices. The person the public list is
  written for wrote these tables, so the table and the position are the whole
  question; the person reading the internal copy is working out what a column
  is, and needs the values to do it.

No export was run and no exported key moved: this task changes two documents and
the code that writes them, so `format` is false by inspection rather than by
comparison. The full suite passes at 1531, up 2 -- one test pins the samples on
the internal side and off the public one, the other pins one table to one line,
since the obvious later edit (a line per column) would quietly undo the
compaction.
