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
| Family | 1,436 |
| Resource | 1,083 |
| Scene | 320 |
| Monster | 77 |
| **Named** | **5,035 of 18,311 -- 27.5%** |
| Unnamed | 13,276 |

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

### `resources.mbs` carries the monster-to-sprite-sheet map -- proven

The finding that phase 4 was asked to measure before porting anything.

`sprite-2-<n>.png` is animation *n* of Stencyl actor 1 -- the actor every
monster is drawn as, and the **one** actor of 63 whose name did not decode,
which is why the largest unnamed family in the game (238 files) has no name.

Inside `resources.mbs`, the **sprite record for resource 2 holds its animation
names in order, and they are monster registration keys**: `mushG`, `mushR`,
`pincermin`, `slimeG`, `Copper`, `Iron`... Each is a length-prefixed name
followed by a frame count and that many frame durations.

**Validated against `D:\Projects\GIT\IdleonSprite`'s hand-written
`monster_map`: 135 of 135, no mismatches.** The alignment is *ordinal*, not
positional -- the *k*th animation record corresponds to the *k*th `sprite-2-*`
file that exists, and 11 of the 249 slots ship no sheet. Lining the parsed names
up against the sorted list of existing file indexes reproduces every one of that
tool's 135 hand-written entries.

So `monster_map` is **derivable, not hardcoded**, and `MonsterDefinitions`
already carries `MovingFrame` (4), `DeathFrame` (12), `Name`, `HeightOfMonster`
and the offsets. What is **not** in the data, as far as this measured:
`hardcode_map` (13 frame sizes) and `hardcode_map_rc` (20 row/column grids).

Two caveats for whoever picks this up. The parser is a byte scan that recovers
**231** animation records, not a decoder of the record format -- it drops some,
which is why the validation is by ordinal position and covers indices 0-172
rather than all 249. And the animation names would name the 238 sprite atlases
whatever happens to phase 4, which is a naming win independent of the GIFs.

### The unnamed sweep

`docs/unnamed-images.md`, from `tools/unnamed_images.py`. 10,933 pictures with
no name, in 777 groups: `bound` 308, `keyed` 14, `resource` 238, `family`
6,964, `none` **3,409**. The ceiling is 3,409 -- pictures with no family to
count through at all. The 14 `keyed` are the ids decision 129 stopped naming
after themselves; the 238 `resource` are the sprite atlases above.
