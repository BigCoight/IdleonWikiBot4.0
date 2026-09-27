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

---

# How stale the prose we hold turned out to be

**Measured 2026-09-01 against the live wiki at `idleon.wiki`, off 1.20d's
pages.** 49 requests, 50 titles each, one at a time. Nothing was written to the
wiki and nothing logged in.

## What was read

| | |
| --- | ---: |
| Pages this project writes that carry prose | **2,991** |
| Distinct titles among them | **2,438** |
| **Read** | **2,005** |
| **Do not exist on the wiki yet** | **674** |
| Redirect somewhere else | 23 |
| Exist and carry no infobox of their kind | 289 |

By kind: npc **112 read, 3 missing, 6 no infobox**; item **1,755 read, 546
missing, 158 no infobox, 2 redirects**; enemy **138 read, 125 missing, 125 no
infobox, 21 redirects**.

## How far our copy had drifted

**Of 261 values where either side carries a paragraph, 143 differ -- 55%.**
1,002 differences in all, on 843 pages.

| kind | count | which side is right |
| --- | ---: | --- |
| Blank against blank: 3.0's cache stored a single space where the page has an empty parameter (706 item, 120 npc), and 33 npc quests the other way | **859** | the wiki |
| Somebody rewrote it (46 npc, 13 item) | **59** | the wiki |
| The wiki has prose and we have none (26 npc, 16 enemy, 15 item) | **57** | the wiki |
| The wiki renamed a template -- `{{CraftReq}}` is `{{ItemDisplay}}` now | **22** | the wiki |
| **We have prose and the wiki no longer does** (3 npc, 2 item) | **5** | the wiki, and it deletes a sentence somebody wrote |
| The page has no row for a quest the game ships | 1 | neither |

Named examples, checked by hand: Bandit Bob's paragraph was reworded; Builder
Bird's *"(for a limited time only) gave us"* is now *"gives the … Type 'give me
hat' while standing under the bird"*; Baba Yaga's hourly-spawn paragraph became a
24-hour one; Bill Brr's *Coin Shenanigans* and *Duckin' and Shatterin'* gained
notes and his *Laughin' Amphibian* lost one; Boop's daily-spawn note is gone from
the wiki entirely.

## What is now carried that was not

| | rows | of which a paragraph |
| --- | ---: | ---: |
| `npc` | 112 | 72, plus 118 quest notes over 345 quest rows |
| `item` | 1,755 | 51 |
| **`enemy`** | **138** | **16** |

**Enemy prose reached our export from nothing at all before this.** 3.0's
`EnemyNoteRepo` holds **37 rows, 21 of them a paragraph**; taking those 37 to the
live wiki gives **6 unchanged, 6 rewritten, 1 removed, 1 monster the game no
longer ships, and 23 whose page carries no `{{InfoEnemy}}`** -- the Soul and
Critter cards, which are item pages. So 3.0's 37 was never 37 monsters' worth of
prose, and the live wiki's 16 is the real figure.

## The other infoboxes were checked and carry nothing

Of the 289 pages that exist and carry no infobox of their kind:

| template | pages | what its `notes` parameter holds |
| --- | ---: | --- |
| `{{InfoStamp}}` | 128 | present, blank on every one |
| `{{Fishingaccessory}}` | 28 | present, blank on every one |
| `{{SkillNode}}` | 33 | **no such parameter** |
| `{{InfoDungeonEnemy}}` | 23 | **no such parameter** |
| `{{Boss}}` | 6 | **no such parameter** |

Reading them would gain nothing, so nothing reads them. **48 of the 125 enemy
pages with no infobox are item pages** -- a monster and an item sharing a display
name -- which is the uploader's problem and not the prose's.

## The old cache is not a fallback

Measured after the read: the only prose `wiki_pages.toml` can still supply that
the live file does not is **16 notes, every one on a page that was read
successfully and no longer carries it** -- 14 the wiki deleted, 2 whose quest row
the page no longer has. A fallback therefore never fills a gap; it resurrects
somebody's deletion, so there is none. Dropping it changes **2 exported pages**,
`Game Message` and `Unmade Character`, neither of which exists on the wiki, and
both only lose a placeholder `|notes= `. The old file is still read for the page
titles and the equipment sets, which are not prose.

## Repaired on the way past

**41 of `wiki_pages.toml`'s 265 quest names had lost their first letter** to
`str.strip("$$NEWLINE$$")`, and the file's header said none had. It had been
checked against the paragraphs, never against the `name` keys. Every one of the
41 matched no quest the game ships, so its note rendered as the unwritten space:
**11 of them carried real prose that reached no page at all.** Repaired from the
live pages. Five rows name a quest neither the game nor the wiki has any more and
are left as they are.

**No value lost a character this time**, and the check is not an assertion about
the code: every value the file holds was searched for in the cached page it came
off, and **290 of 290 are there byte for byte**, first character included -- 4
beginning with `N`, 9 with `L`, 5 with `W`, 1 each with `E` and `I`, and 34 with
a space.

---

# What we write, against the live wiki

**Measured 2026-09-02 over the 1,901 pages that exist on both sides.**

| | before | after |
| --- | ---: | ---: |
| Byte-identical | 48 | **1,143** |
| ItemRepo | 39 | 1,080 |
| EnemyRepo | 0 | 63 |
| NpcRepo | 9 | 0 |

The NPC pages cannot match and should not: **1,187 of their differing lines are
punctuation 3.0 stripped and uploaded**, and ours is the correct text.

Of the 758 pages still differing when this was taken, by who is right:

| lines | | which side |
| ---: | --- | --- |
| 1,187 | punctuation 3.0 stripped, then uploaded | ours |
| 783 | article content no generated page produces | neither |
| 474 | `setname`, disagreeing in both directions -- 287 we write and the wiki does not, 187 it writes and we cannot | unsettled |
| 196 | dialogue the game has changed since somebody edited the page | the game |
| 156 | values 3.0 truncated, and `noquest` counts it scraped wrong | ours |
| 110 | `level` we write and the wiki does not | ours |

## What an upload would do

| | |
| ---: | --- |
| 2,554 | refuse -- no page carries the marker, because this bot has never written one |
| 489 | omit |
| 35 | create |

**833 of the edits would destroy something** -- 5,126 lines, of which 4,087 are
not parameters at all but hand-written article content. `The Button` is 1,031
lines on the wiki and 7 lines here; `Sushi Station` 357 against 7; `Lucky Lad`
loses 249 `{{detdrops}}` rows recorded by hand. **The marker would not stop any
of them**, because a page adopted once is a page the bot then flattens. That is
the argument for the data-table route rather than page ownership.

---

# The changelog reference, counted

**Measured 2026-09-04.** The `_changes/` reference is read from
`../IdleonWikiBot3.0`; the entity pages are still compared against
`-master`, which is what Task A65 established for the export.

## The two 3.0 trees hold the same reference

`_changes/` is **72 files in both**, and after normalising line endings **all 72
are byte-identical** -- `IdleonWikiBot3.0` is CRLF and `-master` is LF, and
nothing else differs. The trees disagree about the *code*: `-master`'s
`repositories/master/Repository.py` has **no `_getChangelogPath` at all**, so
the page-name rule exists only in `IdleonWikiBot3.0`.

Per category, counted by file rather than by directory entry -- `Worlds` and
`Misc` are nested, which is what makes the brief's `Worlds 39` and `Misc 17`
read as flat:

| | files |
| --- | ---: |
| `Misc` (12 + `WeeklyTask` 3 + `Equinox` 2) | 17 |
| `Worlds` (`1` 2, `2` 5, `3` 4, `4` 10, `5` 10 + `Hole` 1, `6` 8) | 40 |
| `Item` | 6 |
| `Enemy` | 4 |
| `Dungeon`, `Talents` | 2 each |
| `Arcade`, `Npc` | 1 each |

## 58 of the 72 are empty

121 bytes: the `div` scaffolding, `==Changes==`, `==New==`, nothing else. The
`changes/*.json` beside them agree on all 72 with no disagreements, and 3.0's
upload gate sits after the write, so **it wrote 72 and would have uploaded 14**.

The fourteen with content, largest first: `SlabItemSortRepo` 99,266 bytes,
`UpgradeVaultRepo` 16,028, `EnemyTableRepo` 12,677, `SpecificItemRepo` 10,999,
`RecipeRepo` 7,976, `EnemyRepo` 7,856, `BubbleRepo` 4,009, `GemShopRepo` 3,244,
`TalentTreeRepo` 1,993, `RandoListRepo` 1,522, `ActiveTalentRepo` 1,111,
`FeatherRepo` 1,083, `TomeRepo` 402, `BossDetailRepo` 231.

## Its vintage: older than the archive, on both sides

Dated by searching every capture's raw sections for each page's `before` and
`after` strings. Only pages with a string that tells the two sides apart can be
dated:

| page | discriminating strings | `before` found in | `after` found in |
| --- | --- | ---: | ---: |
| `Worlds/1/FeatherRepo` | 6 / 6 | **0 of 51** | all 51 |
| `Misc/UpgradeVaultRepo` | 2 / 3 | **0 of 51** | all 51 |
| `Worlds/2/BubbleRepo` | 4 / 4 | **0 of 51** | all 51 |
| `Talents/TalentTreeRepo` | 3 / 10 | **0 of 51** | all 51 |
| `Enemy/BossDetailRepo` | `wolfA` health 20000 to 30000 | **nowhere** | the unlabelled pre-1.00 capture only |

`wolfA` is 60000 in every numbered build and 30000 only in `1a45d0b87905`, which
is the capture that has no entry in `archive/index.json`. **The left-hand build
of the comparison is in no capture we hold**, so of the 72 we reproduce **0 by
content** -- a property of the archive, not of the renderer.

## The form, both sides, counted

| | reference, 72 pages | ours, 1.19b to 1.20 |
| --- | --- | --- |
| templates | `patchnote` 2,360, `/bold` 1,646, `/head` 186, **`ItemDisplay` 132**, `CraftReq` 106, **`patchnote/item` 59** | `patchnote`, `/bold`, `/head` only |
| an absent value | a single space, 719 times | `--` |
| an ungrouped page | `head` is **the row's name**, one per row | `head` is the repository |
| grouped pages | 4 of 14 | every repository whose model declares `Meta.kind` |

`CraftReq` is a template the wiki has since renamed to `ItemDisplay`.

## What the pages carried before this, and after

| on the 1.19b to 1.20 pages | before | after |
| --- | ---: | ---: |
| pages written | 77 | **43** |
| ellipses | 57 on 11 pages | **0** |
| values that are a JSON object or array | present on 7 pages | **0** |
| markdown in a page note | 3 pages | **0** |
| `(no such field)` lines | 9,243 | **0** |

43 rather than 48 because five of the repositories that changed are on the
maintainer's exclusion list.

## The page names, for the repositories that changed

3.0's rule applied to our registry gives **177 page names from 177
repositories, with no clashes**. `SpecificItemRepo` keeps its override.
Four of the reference's 72 have no repository of that name here, and three of
those are renames that would publish under a **second** name:

| reference's page | ours | note |
| --- | --- | --- |
| `Changelog/<v>/Constellations` | `Constellation` | `ConstellationsRepo` is `ConstellationRepo` |
| `Changelog/<v>/Dung Enemy` | `Dungeon Enemy` | |
| `Changelog/<v>/Dung Item` | `Dungeon Item` | |
| `Changelog/<v>/Summon Enemy` | -- | no repository of ours holds it |

**Nothing is published**, so nothing has been created under a second name; the
four are recorded here so a person decides before anything is uploaded.
`Worlds/7/UpgradeRepo` publishing as `Changelog/<v>/Upgrade` is the same kind of
risk from the other direction -- eleven repositories end in `Upgrade`.

## Which repositories publish

**11 of 177 excluded**, in `overrides/layout/changelog_pages.toml`.
`ItemRepo`; the seven carried whole with nothing lost (`BossDetail`, `EnemyNav`,
`MapName`, `Monster`, `Statue`, `TalentDetail`, `TrapBox`); and the three whose
every name a larger publishing repository has (`AccountWideQuest` 95 of 95 in
`QuestNameRepo`, `SteamAchievement` 60 of 60, `Vial` 86 of 86).

**Two disagreements with the reference's 72**: it published `BossDetailRepo` and
`TrapBoxRepo`, and this withholds both, because `EnemyRepo.boss` carries all 18
and `SpecificItemRepo.trapBox` carries all 7.

`reports/repo-overlap.md` is the input and is **stale by exactly seven
repositories** -- `Bonus`, `CodeGrant`, `CompanionBundle`, `CompanionLegacyOdds`,
`CompanionOdds`, `CompanionPool` and `RandoListo2` are in the registry and not in
the report. None of the seven is excluded; none was judged.

## Pages a patch writes, by size of patch

| pair | pages |
| --- | ---: |
| 1.19b to 1.20, a world release | 43 |
| 1.20b to 1.20d | 22 |
| 1.17b to 1.18 | 19 |
| 1.18c to 1.19 | 17 |
| 1.12 to 1.13 | 15 |
| 1.20c to 1.20d | 1 |

---

# The entity pages have drifted since Task A66 measured them

**Measured 2026-09-04 at 1.20d against `-master`, and reproduced identically on
`main` and in this worktree**, so it is not this task's doing.

| | 2026-09-01 | 2026-09-04 |
| --- | ---: | ---: |
| shared | 2,612 | 2,505 |
| **byte-identical** | **1,391** | **407** |
| agree once the reference's own damage is set aside | 107 | 816 |
| unclassified `value` lines | 1,610 | 2,583 |

Nothing in Task A76 touches what an entity page renders, and running the same
command on both trees gives the same numbers to the line. **What moved is
between 2026-09-01 and now**, across Tasks A61, A70, A73, A74, A75 and A77 and the
format-12 re-derive, and it is not diagnosed here.

## The unclassified class, settled against the archive

`wiki-diff --settle`, over all 51 builds. Of the 2,583 unclassified lines, 1,606
sit on a parameter line and can be asked about:

| repository | lines asked | the game moved it | never moved |
| --- | ---: | ---: | ---: |
| `ItemRepo` | 898 | 144 | 754 |
| `NpcRepo` | 306 | 14 | 292 |
| `GemShopRepo` | 243 | **235** | 8 |
| `EnemyRepo` | 134 | 47 | 87 |
| `RecipeRepo` | 25 | 0 | 25 |
| **all** | **1,606** | **440** | **1,166** |

**"Never moved" is not "ours".** The reference predates our oldest capture, so a
value the game changed before 1.00 cannot be told from one we render
differently. 977 further lines are not parameter lines at all -- table rows and
template openings -- and this instrument says nothing about them.
