# Assets, catalogued and named

**Measured, not estimated. Re-measure before trusting it.**

Four successive naming tables and four successive sprite-count tables were
deleted from this file. Only the latest of each stands; where a number moved, the
*reason* it moved is kept, because that is the part worth reading twice.

---

## The catalogue

`_assets.json` by kind, on 1.19:

| Kind | Count | Size |
| --- | ---: | ---: |
| IMAGE | 17,069 | 39.0 MB |
| SOUND | 408 | 12.3 MB |
| MUSIC | 44 | 38.8 MB |
| BINARY | 323 | 0.3 MB |
| TEXT | 92 | 0.2 MB |

Images deduplicated by content hash: **16,232 distinct blobs** — 837 are
byte-identical to another. `assets/data` is 16,122 files of the image bulk, which
is why mirroring the pak path buys nothing.

**`scenes.mbs` and `resources.mbs` only read where the installed `default.pak`
matches the bundle.** Before the Steam recovery that meant a capture's names were
gone with its pak.

## Naming — six routes

Re-measured on 1.20d after the resource table was read through the declarations.

| Route | Named | was |
| --- | ---: | ---: |
| Item — the filename *is* an item's internal name | 2,122 | 2,122 |
| Family — a hand-confirmed binding | 1,432 | 1,432 |
| Resource — Stencyl's `resources.mbs` | **1,100** | 1,084 |
| Scene — Stencyl's `scenes.mbs` | 322 | 322 |
| **Sprite** — the sheet's own animation name (decision 135) | **222** | 221 |
| Monster — the filename is a registration key (decision 126) | 77 | 77 |
| **Named** | **5,275 of 18,390 — 28.7%** | 5,258 |

**The percentage is the wrong thing to read here.** 17 files gained a name and
**159 changed the name they had**: 22 of the 140 records the two readers
disagreed about reach the export, and the sheet route corrected 4 sheets
outright. A route that gains nothing and corrects a name is the more valuable
of the two movements.

**There is no larger seam of this kind left**: measured exhaustively, **78 of the
13,234 unnamed image stems are an exact key in any repository at all**, and 77 of
those are monsters.

**The guard cost 293 names and the card bindings gave 273 back.** Decision 129
rejected a display name that is the id spelled back or the game's own `DONTFILL`;
the other 20 are now honestly `Unnamed` — 8 ids spelled back, 7 `DONTFILL`, and 5
from the game's own placeholder vocabulary (`Filler`, `FILLER`, `ERROR`).

**Decision 129's guard was only on the item route.** `MonsterRepo`'s seven
placeholder names and three `UNDER CONSTRUCTION` rows were still reaching the
catalogue through the others (decision 137).

**72 of the 353 gathered families need no binding at all** — every file already
named, almost always because the filename *is* an item's internal name (decision
122). 270 are genuinely open.

## The export

| | |
| --- | ---: |
| catalogued | 17,440 |
| written | 14,914 |
| left out as a 1x copy | 2,526 (2,244 `_x1` + 282 `Cards*`) |
| skipped | 0 |
| top-level entries | **8**, from 309 |
| in a repository folder | 3,658 |
| under `_other/` | **11,256 — 75%** |

**Where the 631 "missing" sprite atlases were: exported all along**, under the
names Stencyl's table gives them —
`assets/graphics/1x/background-228-0.png` is `_other/_loose/Beach.png`.

> **The export renames, and no total can see a rename.** 15,196 written against
> 17,440 − 2,244 reconciled perfectly while the files were unfindable. That is why
> `images/_index.json` reconciles **by file** (decision 127).

## The unnamed sweep

`reports/unnamed-images.md`. **The ceiling is 3,409** — pictures with no family to
count through at all. Naming work does not move it; only porting does.

---

## Sprites

**216 of 219 sheets cut, 590 GIFs written, 0 withheld, 3 unresolved.**
Re-measured on 1.20c, 2026-08-30. **This supersedes "219 cut, 610 written, 0
unresolved" and the patch did not cause it** -- the same run against 1.20b gives
the identical figures, so the three moved at some earlier, unrecorded point.
The three are `Marble`, `Motherlode` and `Prehistrium`, each *the sheet cuts into
no frames*, and a sheet with no grid is cut into nothing rather than guessed at.

The maintainer worked through all 76 uncertain grids by hand with
`core/tools/assets/grid_check.py`. **The detector was right about 75 of the 76** — the one it
had wrong is 7×6 where the detector said 5×6.

**That one was also on the wrong monster, and the hand-counted grid is what
showed it.** The sheet is `sprite-2-215`, which the ordinal called Dreadnaught
Captain and which the declared ids call `w7b2`, Boomy Mine. 7×6 holds 40 frames,
which is what `w7b2` declares; the 29 it was credited with are `w7b12`'s, on
`sprite-2-214`. The entry is now written against `w7b2` — the measurement stood,
only the name attached to it was wrong.

### The grid is in the game after all, and nothing reads it

**This corrects "the grid is not in the game".** The exhaustive search for it as
`fw`, `fh`, `2fw`, `2fh`, `cols`, `rows` at every offset was looking for a number
in an undecoded record; the record is decoded now, and every animation declares
`across` and `down`. **They reproduce all 76 grids the maintainer counted by
hand.**

Reading them would retire the detector, the audit and `sprite_grids.toml`
together, so it is a task rather than a line and it is not done. What is recorded
here is that the grid is *derived* today, not that the game withholds it.

Detection uses the frame count the game *does* ship: divides evenly, holds the
frames with no empty trailing row, **every cell past the last frame transparent**.
**20 of 20** against the hand-worked grids.

The audit measures four things against the envelope of those twenty: non-bottom
edges touched per frame (≤0.24), empty frames (0), frame aspect (0.83–1.75),
largest frame over median (≤1.60).

**Of the 76 outside it, 44 had only one grid that divides the sheet at all**, and
**32 were flagged on frame shape alone** — the weakest signal, because the twenty
samples are all world-6 and rift monsters and a long monster sits outside the band
while being cut perfectly.

**Tried and dropped — do not retry:**
- **column-major frame order** — explains 1 sheet of 231 against row-major's 20 of 20
- **connectedness** (one blob per frame, what the OpenCV tool tested) — **not a
  signal at all**: `rift1` is 0% single-blob and is a correct cut
- **`HeightOfMonster` as frame height** — right 140 of 223, **fails quietly**

**A suspect cut is not written.** A monster sliced down the middle is a
plausible-looking file in place of a real one. `--include-suspect` writes them.

**An override is a vouching, not a number.** `ratB` written down as 5×5 stayed
withheld because the audit re-judged it — so the file could not rescue the cuts it
exists for. An `overridden` grid is no longer re-judged, but is still audited and
listed so a stale entry stays visible.

**`0 x 0` is a stub meaning nobody has looked**, skipped on read, counted in the
report — which turns an empty file into a worklist.

### 58 sheets were named after the wrong monster

The maintainer read one row of the grid report — *"Armadillo is 6x6, and has 34
frames, so theres something wrong with your algorithm"* — **and the sheet was not
Armadillo.** `sprite-2-239` is the Gold Champion Troll and `sprite-2-238`, filed
as Magician Grub, is the Silver one: same creature, two metals, both 372×360, both
6×6, both 34 frames.

`_animations()` skipped any record it could not read **and carried on counting**.
Some records carry two names in a row, so it walked past two and sprite 2's list
came out **seven short of its 238 sheets**. Everything from `sprite-2-180` on was
named from a list that had slipped.

> **A skipped record in the middle is not one name missing; it is every name after
> it moved along by one.**

**Found with the pictures, because no count can see a rename.** For the 133 sheets
whose grid reads off the pixel bands independently of the record:

| | declared frames == frames drawn |
| --- | ---: |
| before sheet 180 | **90 of 95** |
| after sheet 180 | **11 of 31** |

**Tried and rejected:** a best-fit re-alignment scores 122 of 133 against the old
53 — **and it is a fit, so binding a name to it is decision 22 with a plausible
answer in front of it.** Refusing only sheets whose count admits no grid catches
21 of the 58, because a wrong count often still fits.

### The 60 bound by hand

`overrides/sprites/sprite_sheets.toml` (decision 140). **The `IdleonSprite` hand map is
not in the override** — the derived route already gets all 135 of its pairings
right, so it lives in `tests/data/monster_sheets.toml` as the fixture the route is
held to. The override carries only the 60 the route cannot reach.

| evidence | |
| --- | ---: |
| the picture confirms it — declared frames == cells drawn | **35** |
| held between confirmed neighbours, no grid measurable | 25 |
| **contradicted by the picture** | **0** |

Moving any single pairing and re-optimising the rest costs at least four points.

**All 238 of sprite 2's files are accounted for**: 233 animation names and 5
copies, found by thumbnail difference, every one under 1% of full scale. Copies
stay unnamed.

**What pins it, and what does not.** The 135-pairing fixture stops at
`sprite-2-172` and the slide began at 180, so **it would not have caught the
slip.** The check that would have is arithmetic: every named sheet's frame count
must divide its own picture into a grid. 219 sheets in half a second, **21
failures the day the names were wrong and none now.**

### Still owed

**The records are not read properly.** The layout is legible — a per-animation
trailer in two shapes (eight-byte, and eighty-five-byte carrying what looks like
collision data) and a ten-word pre-name block. Sprite 2 holds **233 names for 238
files**, so recovering the two dropped names still leaves five to explain.

**A chained pair's single count belongs to the *first* name, which is the opposite
of what the parse assumes.** Found from the one wrong grid: `Dreadnaught
Captain`'s sheet holds 40 frames on 7×6 and the record claims 29 — and 29 is
`Boomy Mine`'s, whose sheet has exactly 29 cells drawn. Nothing else is affected
on 1.20a.

---

## The frame boundaries, which moved three times

**Read all three before touching this.** Each reading was measured, and two of
them were still wrong.

| Reading | Verdict |
| --- | --- |
| original | walk began one frame early on all 219 sheets |
| decision 142 | `movingFrame` is the *last* idle frame — **reversed by 161** |
| decision 161 | both markers are counts — right at the idle end |
| Task A26 | frame `DeathFrame - 1` belongs to **nothing** — the `- 2` in the clause beside it |

**Sourced in the bundle, not fitted to a frame count**, because two counts
agreeing is not proof.

Against `IdleonSprite`, comparing **real frames** rather than GIF lengths — the
reference appends **seven** fade frames where this appended six, so a GIF-length
comparison compares two off-by-ones at once:

| | before | after |
| --- | ---: | ---: |
| idle exactly matching | 0 | **109 of 109** |
| walking exactly matching | 0 of 102 | **98 of 102** |
| death exactly matching | 111 of 114 | 111 of 114 |

**`movingFrame` is 0 for 89 monsters**, which under the old reading left the idle
empty — and the code papered over it by writing the walk under the idle's name.
43 of 219 sheets have no idle at all; **40 `Idle` files stopped being written and
33 `Walking` appeared** (decision 162).

**Frame `DeathFrame - 1` is pixel-identical to frame `MovingFrame` on 170 of 219
sheets**, and under half a walk's own median step on 159 of the 195 where that can
be measured. It is the strip closing its loop; playing it put the same pose on
screen twice running.

**Corroborated independently:** over the corpus a duration run starts at
`movingFrame` **6 times and at `movingFrame + 1` never** — the same score, in the
same direction, as the `deathFrame` nobody disputes.

**The comparisons that do not resolve, and none is this boundary:**
- **Hedgehog / Panda** — the reference's `EnemyDetailsRepo.json` predates 1.20a
  and has `DeathFrame` one lower, so **its stale marker and our old one cancelled.**
- **Bunny** — the reference reads `Pet6`'s markers where our sprite-name route
  reads `CritterCard7`'s. Two monster rows, one sheet.
- **Penguin / Sand Giant** — identical markers; the reference's own strip holds one
  frame fewer than the sheet.
- **Cool Bird** — splits 7/9/17 where **its own rule** gives 8/8/17.

**A GIF has one bit of transparency**, so the alpha ramp faded nothing: five of
six frames were pixel-identical to the one before, then a hard cut. It dissolves
by ordered dither now. Rat's death reads 693, 564, 470, 349, 218, 125, 0.

> **Neither the split nor the fade could be seen in a count.** The export reported
> six fade frames and wrote six; they all looked the same. The walk had the right
> *number* of frames; it was the wrong ones.

## Folders under `Sprites/` (decision 138)

Asked in this order, each sheet written **once**:

| Source | Sheets |
| --- | ---: |
| `overrides/sprites/sprite_groups.toml` — `Rift` 5, `Miniboss` 4 | 9 |
| the world `MapDataRepo` gives | 112 |
| `Companion`, from `CompanionRepo` | 68 |
| `_other` | 30 |

**94 sheets are both a world monster and a companion**, which is why the world is
asked first.

**`CompanionRepo` is the roster**, checked against the wiki: all 65 companions it
names are in the table, none missing. The 104 beyond are ones that page has not
caught up on.

**No titan and no world boss has a sprite sheet** — neither folder would hold
anything.
