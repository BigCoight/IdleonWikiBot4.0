# Assets, catalogued and named

Measured, not estimated. Re-measure before trusting it.

## Assets, measured

`_assets.json` on 1.19, by kind:

| Kind | Count | Size |
| --- | ---: | ---: |
| IMAGE | 17,069 | 39.0 MB |
| SOUND | 408 | 12.3 MB |
| MUSIC | 44 | 38.8 MB |
| BINARY | 323 | 0.3 MB |
| TEXT | 92 | 0.2 MB |
| **Total** | **17,936** | **90.6 MB** |

Images deduplicated by content hash: **16,232 distinct blobs, 38.6 MB** — 837 of
the 17,069 are byte-identical to another. Of the image bulk, `assets/data` is
16,122 files and 28.9 MB, `assets/graphics/1x` is 946 files and 10.1 MB.

That 38.6 MB is the one-off seed for the content-addressed blob store in decision
30. **Per-patch image churn is not measured** — only one asset manifest has ever
been captured. Measure it at the second capture.

### Naming, re-measured 2026-08-26 on 1.20a

| Route | Assets named |
| --- | ---: |
| Item | 2,412 |
| Family | 1,163 |
| Resource | 1,083 |
| Scene | 320 |
| **Monster — new, decision 126** | **77** |
| **Named** | **5,055 of 18,311 — 27.6%** |
| Unnamed | 13,256 |

`AssetRepo` had four routes and none of them was the other half of the game's two
id namespaces, so `Boss2A.png` sat unnamed while `MonsterRepo` held its name --
Efaunt. Measured exhaustively: **78 of the 13,234 unnamed image stems are an
exact key in any repository at all**, and 77 of those are monsters. There is no
larger seam of this kind left.

**72 of the 353 gathered families need no binding at all**: every one of their
files is already named, almost always because the filename *is* an item's
internal name. Ten of them were sitting in the review round until decision 122
took them out. 270 are genuinely open.

### Naming on 1.19, measured 2026-08-25 after the scene table landed

| Route | Assets named |
| --- | ---: |
| Item — the filename *is* an item's internal name | 2,393 |
| Family — a hand-confirmed binding in `asset_families.toml` | 1,113 |
| Resource — Stencyl's `resources.mbs` | 1,074 |
| **Scene — Stencyl's `scenes.mbs`, new** | **318** |
| **Named** | **4,898 of 17,936 — 27.3%** |
| Unnamed | 13,038 |

Up from 4,580 and 25.5%. The 318 are `scene-<id>.mbs` and `scene-<id>.scn`, two
files per map across 159 maps — the whole `scene-` family, which is why the
estimate of "~318" turned out exact.

**`scenes.mbs` only reads where the installed `default.pak` matches the bundle**,
the same constraint `_resources.json` has. So 1.19 has scene names and the other
four captures never can: their paks are gone.

The largest unnamed families now are `FarmCrop` (330), `UISkillIcon` (295),
`sprite-2-` (233), `CookingPlate` (215) and `Plat` (203). 1,699 unnamed files have
no trailing number at all, so they have no family to bind.


## Task 18, measured 2026-08-26 on 1.20a

### Naming, after the placeholder guard and the card bindings

| Route | Assets named |
| --- | ---: |
| Item | 2,119 |
| Family | 1,432 |
| Resource | 1,083 |
| Scene | 320 |
| **Sprite -- new, decision 135** | **221** |
| Monster | 77 |
| **Named** | **5,252 of 18,311 -- 28.7%** |
| Unnamed | 13,059 |

The `Sprite` row read 219 before the alignment was fixed and 58 of those were
another monster's name; 161 after, once the naming stopped where the reader
loses count; **221** now that the 60 are bound by hand in
`overrides/sprite_sheets.toml` (decision 140).  

Phase 4 also found that decision 129's guard was only on the item route, so
`MonsterRepo`'s seven placeholder names and three `UNDER CONSTRUCTION` rows were
still reaching the catalogue. Guarding every route took 8 more names off
(decision 137), and the `Sprite` route put 219 on.

Reconciles against decision 126's 5,055 exactly: the item route lost **293** to
decision 129's guard, and the family route gained **273** of them back through
the new card bindings. The other **20** are now honestly `Unnamed`: 8 whose
table entry was their own id spelled back (`BallJoePickle`, `Bullet`, `Cash`,
`Peanut`...), 7 `DONTFILL`, and 5 other words from the game's own placeholder
vocabulary -- `Filler`, `FILLER`, `ERROR`.

### The export

`python -m idleonwikibot images --version 1.20a`:

| | |
| --- | ---: |
| catalogued | 17,440 |
| written | 14,914 |
| left out as a 1x copy | 2,526 (2,244 `_x1` + 282 `Cards*`) |
| skipped | 0 |
| top-level entries | **8**, from 309 |
| in a repository folder | 3,658 |
| under `_other/` | 11,256 -- 75% |

`images/_index.json` names every one of the 17,440 against the path it was
written to or the reason it was not, and the export refuses to finish unless
those cover the catalogue exactly once (decision 127).

### Where the 631 "missing" sprite atlases were

Exported all along, under the names Stencyl's resource table gives them:
`assets/graphics/1x/background-228-0.png` is `_other/_loose/Beach.png`. All 962
of `assets/graphics/1x` are written. The export renames, and **no total can see
a rename** -- 15,196 written against 17,440 - 2,244 reconciled perfectly while
the files were unfindable.

### `resources.mbs` carries the monster-to-sprite-sheet map -- built

Measured first, then built (decision 135). A sprite record carries its
animations -- name, frame count, a literal 1, then that many frame durations --
and **sprite 2's animation names are the monsters' registration keys**.
Validated against `IdleonSprite`'s hand-written `monster_map`: **135 of 135, no
mismatches**.

The correspondence is **ordinal**: 11 of sprite 2's 249 slots ship no picture,
so the *k*th animation belongs to the *k*th sheet that exists.

**The scan skipped what it could not read and kept counting, and that was
wrong** -- see "58 sheets were named after the wrong monster" below. It stops at
the first such record now, so the numbers this table first carried (219 sheets,
5,254 named) were 58 too many.

| | | corrected |
| --- | ---: | ---: |
| sprite sheets named, a sixth route | 219 | **161** |
| assets named | 5,250 | **5,192 (28.4%)** |
| the sweep's `resource` verdict | 238 -> 19 | 238 -> **77** |

### The sprite animations

`python -m idleonwikibot sprites --version 1.20a --report`:

| | first run | names fixed | sheets bound by hand |
| --- | ---: | ---: | ---: |
| sheets cut | 198 | 161 | **219** |
| cuts inside the known-good envelope, written | 101 | 99 | **143** |
| GIFs written | 284 | 278 | **407** |
| cuts outside it, withheld and listed | 97 | 62 | **76** |
| sheets with no possible grid, cut into nothing | 21 | 0 | **0** |

The last row is the check that matters. Every sheet that could not be cut was a
sheet whose name had slipped, so the frame count belonged to a different
picture; with the names right, **every named sheet admits a grid**.

A suspect cut is **not written**. `--include-suspect` writes them for looking
at; the default is that a monster sliced down the middle is a plausible-looking
file in place of a real one.

**The grid is not in the game.** Searched for exhaustively against 20 known
grids as `fw`, `fh`, `2fw`, `2fh`, `cols`, `rows` -- absent at every offset.
`HeightOfMonster` gives the right frame height for **140 of 223** and fails
quietly on the rest, so it only breaks ties.

Detection uses the frame count the game *does* ship: divides evenly, holds the
frames with no empty trailing row, and every cell past the last frame
transparent. **20 of 20** against the hand-worked grids.

The audit measures four things against the envelope of those twenty -- non-bottom
edges touched per frame (max 0.24), empty frames (0), frame aspect (0.83-1.75),
largest frame over median (max 1.60). Of the 97 outside it, **25 are flagged on
shape alone**, which is the weakest signal: the twenty samples are all world-6
and rift monsters, and a genuinely long monster sits outside that band while
being cut perfectly. The other 72 carry pixel evidence as well.

Three things were tried and dropped, recorded so they are not tried again:
**column-major** frame order explains 1 sheet of 231 against row-major's 20 of
20; **connectedness** (one blob per frame, what the OpenCV tool tested) is not a
signal at all -- `rift1` is 0% single-blob and is a correct cut; and
**`HeightOfMonster` as the frame height** is right 140 of 223 times.

Folders under `Sprites/`, in the order they are asked (decision 138), each
sheet written once:

| Source | Sheets |
| --- | ---: |
| `overrides/sprite_groups.toml` -- `Rift` 5, `Miniboss` 4 | 9 |
| the world `MapDataRepo` gives | 112 |
| `Companion`, from `CompanionRepo` | 68 |
| `_other` | 30 |

**`CompanionRepo` is the companion roster**, checked against
`idleon.wiki/wiki/Pets`: all 65 companions that page names are in it, none
missing. The 104 beyond it are ones the wiki, last updated four months ago, has
not caught up on. 94 sheets are both a world monster and a companion, which is
why the world is asked first.

**No titan and no world boss has a sprite sheet** -- `TitanRepo`'s 35 names are
in no monster table and `BossDetailRepo`'s 18 keys have no sheets -- so neither
folder would hold anything.

### The unnamed sweep

`docs/unnamed-images.md`, from `tools/unnamed_images.py`. **10,776** pictures
with no name, in 777 groups; the ceiling is **3,409** -- pictures with no family
to count through at all, and phase 4 did not move it. What phase 4 moved was
`resource`: 238 -> 77, because the sprite atlases the parse can account for now
have names. It read 19 before the alignment was fixed, when 58 more of them had
names that were not theirs.


### 58 sheets were named after the wrong monster -- fixed 2026-08-26

Decision 139. The maintainer looked at one row of the grid report -- "Armadillo
is 6x6, and has 34 frames, so theres something wrong with your algorithm that
thinks its 25 frames" -- and the sheet turned out not to be Armadillo at all.
`sprite-2-239` is the **Gold Champion Troll**; `sprite-2-238`, filed as Magician
Grub, is the Silver one. Same creature, two metals, both 372x360, both 6x6, both
34 frames.

`_animations()` skipped any record whose shape it could not read and carried on
counting. Some records carry two names in a row, so it walked past `w7b2` (Boomy
Mine) and `MotherlodeFISH` (Trench Fish), and sprite 2's list came out **seven
short of its 238 sheets**. Everything from `sprite-2-180` on was named from a
list that had slipped.

Found with the pictures, because no count can see a rename. For the 133 sheets
whose grid can be read off the pixel bands without consulting the record:

| | declared frames == frames drawn |
| --- | ---: |
| sheets before 180 | **90 of 95** |
| sheets after 180 | **11 of 31** |

The scan now stops at the first record it cannot hold. Narrow on purpose: binary
reading as a name is common, binary reading as a name *followed by another name*
did not happen once on 1.20a, and all five sprites it stops on stop on a real
name. It costs 130 of 663 animations across the catalogue.

Two approaches were tried and rejected. A best-fit re-alignment against the
pictures scores **122 of 133** against the old 53 -- and it is a fit, so binding
a name to it is decision 22 with a plausible answer in front of it. Refusing only
the sheets whose count admits no grid catches **21 of the 58**, because a wrong
count often still fits: `fm_rat`'s 31 frames sit happily in the Bronze Champion
Troll's 6x6.

**Still owed.** Reading those records properly. The layout is legible -- a
per-animation trailer in two shapes, an eight-byte one and an eighty-five-byte
one carrying what looks like collision data (`0.1`, `0.2`, `-1000` and a shape
id), and a ten-word pre-name block. Sprite 2 holds **233 names for 238 files**,
so recovering the two dropped names still leaves five sheets to explain. One of
those five, `sprite-2-240`, is byte-identical to `sprite-2-176`.


### The 60 sheets bound by hand -- 2026-08-26

Decision 140. `overrides/sprite_sheets.toml`, after the maintainer produced
`IdleonSprite`'s hand-written `monster_map`: "we have to somehow incorporate it
and add to it with the missing names."

The map itself is not in the override, because the derived route already gets
every one of its 135 pairings right. It is in `tests/data/monster_sheets.toml`
as the fixture the route is held to. The override carries only the 60 the route
cannot reach.

| evidence for the 60 | |
| --- | ---: |
| the picture confirms it -- declared frames == cells drawn, on a grid measured off the pixel bands | **35** |
| held between confirmed neighbours; no grid measurable off the sheet | 25 |
| **contradicted by the picture** | **0** |

Moving any single pairing elsewhere and re-optimising the rest costs at least
four points of that evidence. Spot-checked by eye at the row that started it:
`sprite-2-246` is an armadillo, `sprite-2-245` is a grub in a wizard's hat.

**All 238 of sprite 2's files are accounted for**: 233 animation names and 5
copies. `sprite-2-188` and `sprite-2-221` are two more of the Balloonfish sheet
`w7a5` takes, `sprite-2-208` copies Mantaray's, `sprite-2-228` copies Glimbo's,
and `sprite-2-240` is the same 95-byte blank as `sprite-2-176`. Found by
thumbnail difference, every one under 1% of full scale. They stay unnamed, as
decision 131's 1x card copies do.

**What pins it, and what does not.** The 135-pairing fixture stops at
`sprite-2-172` and the slide began at 180, so *it would not have caught decision
139*. The check that would have is beside it: every named sheet's frame count
has to divide its own picture into a grid. Arithmetic only, 219 sheets in half a
second, 21 failures the day the names were wrong and none now.


### Checking a grid is looking at one now -- 2026-08-26

Decision 141, after "make it as easy as possible for me to manually check every
sheet".

Three things were wrong with the worklist before it was one:

| | |
| --- | --- |
| an override set the grid and the audit withheld it anyway | measured: `ratB` written down as 5x5 stayed withheld. An `overridden` grid is no longer re-judged -- the entry **is** the vouching |
| a monster with two sheets could not have a grid for each | `ghost` ships two; entries are keyed `(monster, sheet)` now, the stem optional |
| an empty file said nothing about what was left | every unsure sheet is written out as a `0 x 0` stub, skipped when read, counted in the report |

`python -m idleonwikibot.tools.grid_check --version 1.20a` shows each sheet with
the grid drawn on it and the cells past the last frame in a second colour --
those are the ones that have to be empty, so the check is looking rather than
counting. It redraws as the answer is typed, refuses a grid that does not divide
the picture, and writes the entry. The file is edited as text so the comments
above each entry survive.

`docs/sprite-grids.md` gained a link to every sheet, its pixel size, the other
grids that would divide it, and a gallery of all 76 at the bottom.

**Of the 76, 44 have only one grid that divides the sheet at all** -- for those
the question is only whether that grid is right -- and **32 are flagged on frame
shape alone**, the weakest of the four signals. `ratB` is filled in as the
worked example: five across, five down, all 25 cells drawn, and the audit's only
complaint was that a rat is 2.81 times as wide as it is tall.


### Every sheet cut -- 2026-08-26

The maintainer worked through all 76 grids with `tools/grid_check.py` and the
export finished:

| | before | after |
| --- | ---: | ---: |
| sheets cut | 143 | **219** |
| GIFs written | 407 | **610** |
| withheld | 76 | **0** |
| unresolved | 0 | **0** |

**The detector was right about 75 of the 76.** The one it had wrong is
`Dreadnaught Captain`: 5 x 6 where the sheet is 7 x 6.

The report stops calling a vouched-for cut withheld. The same sheets stay listed
-- the audit goes on measuring a hand-written grid even though it no longer
overrules one, which is how a stale entry stays visible -- but the wording
follows whether anything is actually being held back.

**Still owed, and found by that one correction.** `Dreadnaught Captain`'s sheet
holds 40 frames on its 7 x 6 grid and the record claims 29, so its death
animation is eleven frames short. The 29 is not its own: `w7b12`'s record is one
of the two carrying a second name where the count belongs, and 29 is the count
of `w7b2` beside it -- `Boomy Mine`, whose sheet has exactly 29 cells drawn in.
So a chained pair's single count belongs to the **first** name and the second has
none, which is the opposite of what the parse assumes. Nothing else is affected
on 1.20a: the only other pair is `MotherlodeFISH`/`slimeB` and that sheet is
blank. Fixing it properly wants either the record read for real or a `frames` on
the grid entry.


### The split and the fade, both wrong since they landed -- 2026-08-26

Decision 142, from the maintainer reading the tool this replaces against it.

| | |
| --- | --- |
| `movingFrame` is the **last** frame of the idle, not the first of the walk | the walk began one frame early on all 219 sheets |
| `movingFrame` is 0 for **89 monsters** | which left the idle empty, and the walk was written out under the idle's name -- so those monsters had no walking animation |
| a GIF has **one bit** of transparency | so the alpha ramp faded nothing: five of six fade frames identical to the one before, then a hard cut |

Animations written: 610 -> **629**. The fade dissolves now, by ordered dither,
which is what compositing masks amounted to in the tool this replaces. Rat's
death reads 693, 564, 470, 349, 218, 125, 0 opaque pixels where it used to read
693 six times and then 0.

Neither could be seen in a count, which is the thing worth remembering: the
export reported six fade frames and wrote six, and the walk had the right
*number* of frames.


## Task 22, measured 2026-08-27 on 1.20a

### The idle animations were carrying a walking frame

`MovingFrame` is a **count of idle frames**, not the last frame of the idle
(decision 161, reversing half of decision 142). The `+ 1` put the first walking
frame at the end of every idle loop, on all 219 sheets.

Sourced in the bundle, not fitted to a count -- the game's own `ActorEvents_1`
wraps a standing actor to frame 0 once the frame reaches `_MovingFrame`, and
jumps a moving one to `_MovingFrame` whenever it is below it. Corroborated by
the resource table's per-frame durations: `ratB` holds 85ms across frames 9 to
17 where its markers are 9 and 18, and over the corpus a duration run starts at
`movingFrame` **6 times and at `movingFrame + 1` never** -- the same score, in
the same direction, as the `deathFrame` nobody disputes.

Against `IdleonSprite`'s output, over the animations both tools write:

| | before | after |
| --- | ---: | ---: |
| idle exactly matching the reference | 0 | **109** |
| idle one frame longer than it | 109 | 0 |
| idle where the reference has 5-10 and we had 1 | 18 | -- no idle written |
| walking one frame longer than the reference | 0 | **113** |

That last row is not a regression. The reference slices `[:movingFrame]` and
`[movingFrame + 1:deathFrame]`, so **the frame at `movingFrame` goes nowhere**;
its idle is right and its walk is one short, and it cannot be both. Matching its
counts is what would have installed the next off-by-one.

**Two comparisons do not resolve, and are not this boundary.** `Bunny`: the
reference reads `Pet6`'s markers for `sprite-2-124` where our sprite-name route
reads `CritterCard7`'s -- two monster rows, one sheet. `Cool Bird`: identical
markers and totals on both sides, but the reference splits 7/9/17 where its own
rule gives 8/8/17. (`Panda` and `Hedgehog` differ for a third reason: the
reference's `EnemyDetailsRepo.json` predates 1.20a and has `DeathFrame` one
lower.)

### What the export writes now

| | before | after |
| --- | ---: | ---: |
| sheets cut | 219 | 219 |
| animations written | 617 | **610** |
| `Idle` files that stop being written | -- | **40** |
| `Walking` files that appear | -- | **33** |

The 40 are the `movingFrame == 0` monsters -- **43 of the 219 sheets** -- which
have no idle animation at all (decision 162). 19 of them had a real walk written
under the idle's name and a one-frame idle beside it; the rest are mining nodes
and rocks whose whole pre-death strip is one frame.

Verified by looking, both populations. Rat's old idle ended on the crouched
running pose; Globohopper's 10-frame hop was a 1-frame `Idle` and a 9-frame
`Walking`.

## Task 26, measured 2026-08-28 on 1.20b

### The walk stopped one frame short of the death

Against `IdleonSprite`'s output, comparing **real frames** rather than GIF
lengths -- the reference appends **seven** fade frames (six composited masks and
a blank) where this appended six, so a GIF-length comparison compares two
off-by-ones at once. Measured: `reference Death GIF - (total - DeathFrame)` is 7
on 111 of the 114 comparable deaths.

| | before | after |
| --- | ---: | ---: |
| walking exactly matching the reference | 0 of 102 | **98 of 102** |
| walking one frame longer | 98 | 0 |
| death exactly matching | 111 of 114 | 111 of 114 |
| idle exactly matching | 94 of 114 | 94 of 114 |

**The frame at `DeathFrame - 1` is pixel-identical to the frame at
`MovingFrame` on 170 of the 219 sheets**, and under half a walk's own median
frame-to-frame step on 159 of the 195 where that can be measured. It is the
strip closing its own loop, and playing it put the same pose on screen twice
running. Confirmed by eye on Rat and Slime.

**The four that do not fit, and none of them is this boundary.** The reference's
`EnemyDetailsRepo.json` has `DeathFrame` one lower for **Hedgehog** (11 against
12) and **Panda** (12 against 13), so their walks are one short there and their
deaths agree with ours only because its stale marker and our old one cancelled.
**Bunny** reads `Pet6`'s markers for `sprite-2-124` where our sprite-name route
reads `CritterCard7`'s. **Penguin** and **Sand Giant** carry markers identical
to ours, so their one-frame death difference is the reference's own strip
holding 41 and 34 frames where the sheets hold 42 and 35. **Cool Bird** splits
7/9/17 where its own rule gives 8/8/17.

### The fade

Six dissolve steps and then an empty frame, from five and an empty frame. The
comment claimed the six matched the six masks the tool this replaces composites;
it did not, because the sixth step *was* the blank. Rat's death now reads
693, 564, 470, 349, 218, 125, 0 across seven appended frames.
