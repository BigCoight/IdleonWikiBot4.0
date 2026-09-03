---
task: 61
bump: minor
format: true
renderer: false
---
- `resources.mbs` is read through the type declarations the bundle ships, and
  the reader that scanned it for plain text is gone. One reader, one pass:
  `extract/resources.py` and `extract/resource_pass.py` are retired and
  `mbs_pass` writes `_resources.json` beside the maps, which already holds the
  declarations.
- **Two monsters were shipping under each other's names.** `sprite-2-214` is a
  pirate captain in a skull hat and went out as Boomy Mine; `sprite-2-215` is a
  spiky mine and went out as Dreadnaught Captain. `sprite-54-43` is a smelter
  and went out as `BossDoor3`.
- A sheet is now tied to its animation by the animation's **own id**, which is
  the number in the filename, rather than by counting. Counting was wrong on
  **75 of the 534** sheets it vouched for, measured against the size each
  animation records for its own picture.
- That size is the check the id rule rests on: the record says how big its
  sheet is, and on 1.20d it is the shipped PNG's own size for **855 of 855**.
  `Resource.aligned` is gone and a test stands in its place -- nothing counts,
  so nothing can lose count.
- **140 of 691 records were named wrongly**, mostly with the record's own id
  read back as text: `' '`, `'!'`, `'$'`, incrementing with the id. 22 of them
  reach the export -- 14 sounds (`'k'` was `GrassMaps`), 8 actor types.
- A sprite sheet is named before the sprite it belongs to. The actor type has
  one name for all of its files, so asking it first calls all 238 of sprite 2's
  pictures `Monster` and leaves the sprite export nothing to cut.
- `overrides/sprites/sprite_sheets.toml` is empty. The declared ids reproduce
  **57 of its 60** hand-worked bindings and all 35 hand-measured frame counts;
  the 3 they contradict are exactly the entries whose note says the picture
  could not be measured. The loader and its two refusals stay for a build that
  breaks the rule.
- One `sprite_grids.toml` entry moved to the monster it was always measured on:
  7x6 was counted off `sprite-2-215`, which is `w7b2` and has 40 frames, not
  `w7b12` and its 29.
- **416 export rows change and none is added or removed**: 159 display names,
  334 frame counts, 19 naming routes. Named assets 5,258 -> 5,275 of 18,390.
- The corrected pictures were looked at rather than assumed, and the one new
  sheet that is blank -- a 125x104 `MotherlodeFISH` -- is audited suspect and
  withheld rather than written.
- **The game does ship the sprite grid**, which `sprites/grid.py` said it did
  not: every animation declares `across` and `down` and they reproduce all 76
  grids counted by hand. Reading them would retire the detector, the audit and
  the override file together, so the claim is corrected and the work is not
  done here.

`format` measured: the same capture extracted with the old code and the new
differs in **exactly one section file, `_resources.json`**; every other section
and `_manifest.json` are byte-identical. In the export only `AssetRepo` reads
that section, and 416 of its 18,390 rows move.

`renderer` measured on the other artefact: no section the deciphered logic reads
changed, and nothing under `core/logic/` is touched, so no rule's text can
differ.

Test count 2,923 -> 2,924. The 13 tests of the retired scan are replaced by 14
about the id rule, the section's two required fields, and the older section
shape that 50 capture directories still hold.
