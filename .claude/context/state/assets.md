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
| **Sprite -- new, decision 135** | **219** |
| Monster | 77 |
| **Named** | **5,250 of 18,311 -- 28.7%** |
| Unnamed | 13,061 |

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
so the *k*th animation belongs to the *k*th sheet that exists. The scan recovers
**231** of the animations and skips the rest rather than shifting the list.

| | |
| --- | ---: |
| sprite sheets named, a sixth route | **219** |
| assets named | 5,035 -> **5,254 (28.7%)** |
| the sweep's `resource` verdict | 238 -> **19** |

### The sprite animations

`python -m idleonwikibot sprites --version 1.20a --report`:

| | |
| --- | ---: |
| sheets cut | 198 |
| cuts inside the known-good envelope, written | **101** |
| GIFs written | **284** |
| cuts outside it, withheld and listed | **97** |
| sheets with no possible grid, cut into nothing | **21** |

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

`docs/unnamed-images.md`, from `tools/unnamed_images.py`. **10,718** pictures
with no name, in 777 groups: `bound` 312, `keyed` 14, `resource` **19**,
`family` 6,964, `none` **3,409**. The ceiling is 3,409 -- pictures with no
family to count through at all, and phase 4 did not move it. What phase 4 moved
was `resource`: 238 -> 19, because the 219 sprite atlases now have names.
