# The wiki's pages, and what 3.0's export actually is

**Measured 2026-09-01 against `../IdleonWikiBot3.0-master` and our 1.20d.**
Everything here is a count taken with `wiki-diff`, not an impression.

`state/port.md` also holds 3.0 numbers, and they are about a different thing:
how many of the game's tables 3.0's reader could name. Nothing here contradicts
it and nothing here was taken from it.

---

## What the reference export is

| | |
| --- | ---: |
| Entity pages, 11 repositories | **2,657** `.txt` |
| Changelog pages, 8 categories | **72** |
| Stray file at the root | `RecipeRepo.zip` |

**The brief's 2,669 is not reproduced**; 2,657 is the count, and 2,658 files if
the zip is included.

**The exporter that wrote them does not exist.** `exportWikiMult` and
`exportWikiSingle` appear nowhere in 3.0 except inside a commented-out block in
`main.py`. The `writeWiki` methods survive on 31 classes and **do not reproduce
3.0's own pages** -- the NPC pages carry `birthweight`, `starsign` and `mmm`,
which the surviving `NpcHead` no longer has. **Matching 3.0 means matching the
files.**

## It is not one snapshot, and each repository has its own age

| Artefact | Age, and how it was dated |
| --- | --- |
| `exported/repo/` JSON | **1.19 exactly.** All 2,400 of its items are in our 1.19 and none is missing; at 1.18c five are missing. |
| `wikitext/NpcRepo/` | **1.04 or earlier.** Rendering our data at every build and comparing on what the game says peaks at 78 of 96 up to 1.04c and falls to 74 from 1.05. |
| `wikitext/EnemyRepo/` | **Before 1.00.** Its health, experience, defence and speed match an unlabelled pre-1.00 capture on 196 of 290 monsters, against 146 for every numbered build. |
| The NPC head cache | States its own: Steam build **208**. |

3.0's own repository JSON holds **121 NPCs** and its wikitext holds **96 pages**
-- so the 25 without a page are 3.0's selection and not the game changing. They
are all present at our 1.00 too.

## What we write, and how much of it is the same

**Measured at 1.20d.** "Agree" means every difference on the page belongs to the
reference itself.

| Repository | ours | 3.0 | identical | agree | new | missing |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| ItemRepo | 2,461 | 2,103 | **1,184** | 45 | 281 | 60 |
| EnemyRepo | 384 | 355 | **176** | 1 | 98 | 69 |
| NpcRepo | 121 | 96 | 0 | **61** | 26 | 1 |
| DropTableRepo | 49 | 41 | **27** | 0 | 8 | 0 |
| TrapBoxRepo | 7 | 8 | **3** | 0 | 0 | 1 |
| WeeklyBossRepo | 1 | 1 | **1** | 0 | 0 | 0 |
| RecipeRepo | 7 | 6 | 0 | 0 | 1 | 0 |
| GemShopRepo | 1 | 1 | 0 | 0 | 0 | 0 |
| SlabItemSortRepo | 1 | 1 | 0 | 0 | 0 | 0 |
| **Total** | **3,032** | **2,612** | **1,391** | **107** | **414** | **131** |

**VendorRepo (8 pages) and TalentTreeRepo (37) are not written**, and both are
missing data rather than missing code -- see below.

## Every class of difference, and which side is right

| lines | class | which side |
| ---: | --- | --- |
| 1,192 | Punctuation 3.0's reader lost. It split the game's rows on commas, quotes and semicolons: **its NPC pages hold no semicolon and no double quote at all**, against 1,898 apostrophes, which is how the set was established. | **ours** |
| 99 | Values 3.0 truncated. `str.strip("$$NEWLINE$$")` treats its argument as a set of characters, so a value beginning with `$ N E W L I` lost it -- `starsign=eo`, `mmm=awless`. | **ours** |
| 18 | `Unknown`, written into a field 3.0 had no value for. | **ours** |
| 29 | Prose nobody has written. | neither |
| 1,610 | A value that is simply different. | **the game**, in every case looked at |

Named examples of the last, checked by hand: Djonnut's quest was rewritten
between 3.0's export and now, Desert Davey's gate moved from Lv. 35 to Lv. 50,
Green Mushroom's health went 15 to 32 and its card 0.001 to 0.002, `Pet Egg`
became `Mob Egg`, and `noquest` was a scraped count that disagreed with the real
one for 23 of 94 NPCs.

## What the pages need that this project does not hold

| What | Where it bites | Size |
| --- | --- | ---: |
| A shop's purchase price | `VendorRepo` cannot be written at all | 8 pages |
| A talent's form, cooldown, action time, mana cost and two table values -- `TalentRepo` reads two of the four parallel lists `TalentDescriptions` ships | `TalentTreeRepo` cannot be written at all | 37 pages |
| `recipefrom` | The anvil's slots | 379 slots on 6 pages |
| A row's *kind*, for the changelog's table headings | 3.0 grouped changed rows by `Bow`, `Pickaxe`; a changelog row does not carry it | every changelog page |
| Untruncated values in a changelog | `PatchPages` cuts a value to 70 characters for reading, so a long description change reaches a page as a window | changelog pages only |

The first three are scraped wiki data or an unread column, and none of them is
invented. The last is fixable by threading `VALUE_LIMIT` through
`changelog.build`, which was not done here because it touches shared display
code for one consumer's benefit.

## Found while joining the two

**`overrides/tables/npc_heads.toml` had one row keyed by the wiki's page title**
-- `Dog Bone (NPC)` -- where the file is keyed by the NPC's name. Nothing
matched it, so that NPC's hand-written location, star sign and maiden name never
reached it and the joke fields were re-rolled every run. Repaired; the count of
NPCs placed by the game but undeclared by hand goes **27 to 26**.
