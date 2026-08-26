---
task: 18
bump: minor
format: false
---
- The sheet a monster is drawn on can now be written down.
  `overrides/sprite_sheets.toml` binds a registration key to a file stem, and an
  entry always wins -- the same rule `sprite_grids.toml` uses, and for the same
  reason: the bindings worth writing are the ones the derived answer gets wrong.
  Two entries for one monster, or two monsters on one sheet, are refused when
  the file is read.
- **The 58 monsters decision 139 unnamed are back, and on the right pictures.**
  1.20a names **221** sheets rather than 161 and cuts **407** animations rather
  than 278, with nothing unresolved. Armadillo is `sprite-2-246`; the sheet it
  used to ship as is the Gold Champion Troll's.
- The animation scan keeps reading past the point it loses count and records how
  far the *positions* can be trusted, rather than throwing the rest away. The
  names and frame counts after that point are still the record's own -- what was
  lost is which file they belong to -- so a bound sheet gets its frame count
  looked up by name, and its GIFs with it.
- `tests/data/monster_sheets.toml` holds the 135 pairings somebody worked out by
  hand years ago, and the suite holds the route to them: **135 of 135**.

The `format` flag was measured, not judged: 1.20a extracted and exported at
`01d3a6c` in a worktree and again here, key sets identical across all 352 files.

How the 60 bindings were arrived at, since a name bound from a guess is what
decision 22 forbids. The order is not negotiable -- animations and files both run
one way -- so the assignment is a monotone alignment scored on evidence. 35 of
the 60 the picture confirms outright: the declared frame count equals the number
of cells actually drawn in, on a grid measured off the pixel bands without
consulting the record. The other 25 sit between confirmed neighbours with
nowhere else to go. None is contradicted by its picture, and moving any single
one elsewhere costs at least four points of that evidence.

All 238 of sprite 2's files are now accounted for: 233 animation names and 5
copies (two more Balloonfish sheets, one Mantaray, one Glimbo, and a 95-byte
blank), found by thumbnail difference and left unnamed as decision 131 left the
1x card copies.

Worth being plain about coverage: the 135-pairing fixture stops at
`sprite-2-172` and the slide began at 180, so it would **not** have caught
decision 139. The check that would have is beside it and runs on every capture
-- every named sheet's frame count must divide its own picture into a grid.
