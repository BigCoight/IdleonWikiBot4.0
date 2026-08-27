---
task: 22
bump: patch
format: false
---
- Idle animations no longer end on a walking frame. `MovingFrame` is a count of
  idle frames, not the last frame of the idle, so the idle is `frames[:n]` and
  the walk starts at `n`. Proved from the game's own actor code in the bundle
  and corroborated by the resource table's per-frame durations, not by matching
  a frame count. Against the hand-tuned tool's output the idle now agrees on
  109 of 109 comparable animations, where every one differed before.
- A monster that never stands still gets no `Idle` file. 43 of the 219 sheets
  have `MovingFrame == 0`; 19 of them had a real walk written out under the
  idle's name with a one-frame idle beside it. 617 animations become 610.
- A rule the changelog shows whole is now broken one read of the game's data or
  the player's save per line, so the ordinary line diff finds the change.
  `ArbitraryCode.KillPerKill` showed 3,580 characters to find the 80 that moved
  and now marks two lines of 40. The stored `_rules.json` is untouched and
  asserted byte-identical.
- A row a patch added says what it is. 387 rows across 1.19 to 1.20 read
  **new** with both value columns empty, including a whole new card whose
  monster, effect and category the repository was already holding.
- A field whose value is a list or a nested object is diffed inside the value:
  which index moved, which field path moved, and a long string windowed around
  the change instead of cut from the start. 312 rows of one comparison printed
  the same 70-character prefix in both columns.
- A row keyed by a bare number is headed by its name with the number kept
  beside it -- `Castle Convene  (225)`. 30 repositories are keyed by a number
  and 8 ship a name; seven models declare which field carries it.

`format` measured, not judged: 1.20a exported with the pre-task code and with
this, `repo/` and `ts/` both byte-identical. The `Meta.title` key is a class
declaration and adds no field to any model.

Not done, deliberately. `DeathFrame` is untouched -- it was already right, and
symmetrising it on principle is how this boundary got moved the first time. The
slicer is not taught about a repeated subexpression: measured first, 1 of the 10
rules shown whole is that shape. The 22 numeric-keyed repositories with no name
to show are left alone; that is a naming gap, not a rendering one.
