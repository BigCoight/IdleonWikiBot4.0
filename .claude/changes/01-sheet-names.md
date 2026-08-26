---
task: 18
bump: patch
format: false
---
- A sprite sheet is tied to its monster by position -- the kth animation in the
  game's resource table belongs to the kth sheet that ships -- and the scan that
  reads those animations used to skip a record it could not parse and keep
  counting. It cannot: a skipped record moves every later sheet along by one. On
  1.20a that put **58 of the 219 named sheets under another monster's name**,
  from `sprite-2-180` to the end. `sprite-2-239` is the Gold Champion Troll and
  was filed, animated and shipped as Armadillo.
- The scan now stops where it loses count, so a sheet past that point keeps its
  internal name instead of taking somebody else's. 1.20a names 161 sheets rather
  than 219, and **every one of them now admits a grid** -- the 21 sheets no grid
  could be found for are gone, and they were all in the region the names had
  slipped.
- The grid report separates the two kinds of missing. A sheet nobody has counted
  is a worklist; a sheet nobody can name is not, because no override will help.

The `format` flag was measured, not judged: 1.20a was extracted and exported at
`ddf33f3` in a worktree and again here, and the key sets of the 352 exported
files are identical -- 0 added, 0 removed.

How the wrong names were found, since no count can see a rename: for the 133
sheets whose grid can be read off the pixel bands without consulting the record,
the declared frame count matches what is drawn 90 times in 95 before sheet 180
and 11 times in 31 after it. A best-fit re-alignment scores 122 of 133 against
the old 53 and was **not** used -- it is a fit, and binding a name to a fit is
the thing decision 22 forbids.
