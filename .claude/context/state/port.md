# The 3.0 port gap

**Measured, not estimated. Re-measure before trusting it.**

Five successive coverage snapshots were deleted from this file rather than kept:
a series of superseded numbers reads as a set of live ones. Only the latest
stands, with the reasons the earlier ones existed folded in where they still say
something.

---

## Coverage, 2026-08-27

**130 of 159 — 82%**, from 75 of 160 (47%) when the task began.

| Bucket | Count |
| --- | ---: |
| Ported under the same name | 119 |
| Renamed, evidenced by a shared section | 11 |
| Dropped, or moved to `overrides/` | 6 |
| Outstanding | 29 |
| **Total in the fork** | **165** |

**Every repository that can be ported is ported.** The 29 outstanding are not
work anybody left undone; each waits on an answer:

| Why | Count |
| --- | ---: |
| Reads a ragged-section index nobody has named | 24 |
| Behind one of those | 3 |
| Not a parsed section — transcribed from the bundle's actor setup | 2 |

The 24 read 8 unnamed `HolesInfo` indices, 19 `Spelunky` ones, and a handful in
`NinjaInfo` and `SummonEnemies`. **The logic cannot name them**: `_rules.json`
reads 16 `HolesInfo` indices and **every one is already in the override**, while
none of the unnamed ones appears at all. **They are developer questions, not
work.**

## Two trees, and every earlier number measured the wrong one

| Tree | Repositories | Era |
| --- | ---: | --- |
| the maintainer's own | 120 | 2.28, no World 6/7 |
| **the fork** (decision 53) | **165** | current |

A **strict superset by repository name**, and it was already the port source in
practice. **It is not a superset by field**: across the 145 shared models exactly
one is poorer in the fork — `NpcHead`, missing the three values decision 4 keeps.

---

## The port number measures 3.0, not the game

**82% ported is 82% of what 3.0 could see.**

Measured on 1.20c, 2026-08-30.

| | Count |
| --- | ---: |
| Tables the extractor writes | **310** |
| Tables a repository reads (after the three catch-up batches) | **174** |
| Tables nothing reads | 136 |
| Of those, never within 3.0's reach either | **131** |

3.0's `CodeReader` names **131** tables. **So 4.0 already reads more of the game
than 3.0 ever could, and finishing the port finishes 3.0's coverage rather than
the game's.** `reports/unread-sections.md` ranks the rest with a width hint;
regenerate with `core/tools/reports/unread_sections`.

**Thirty-five tables nothing had read were ported in three batches** (133 → 150 →
161 → 174). The first two took the class tree, the vials, the worship system,
three markets, the skill list, the quest ordering and the Steam achievement
mapping. The third took ninja equipment, the Fountain and Cosmo upgrades, the
Emperor's bonuses, the Rift's tasks, rewards and monster ladder, the Death Note,
the talent enhancements, the arcade reward tables, the stamp bonus vocabulary,
the carry-capacity bags, the obol enums and seven items' extra descriptions --
**13 sections, 15 repositories, 576 rows.**

**The unread count is not a backlog.** Of the 136, **19 are translations of
tables already published** -- 6 `NPCdialogue*` and 13 `*LANG` -- and the rest is
dominated by OpenFL runtime scaffolding (`get_platformName`, `isAccessible`,
`onMainThread`) and UI geometry with no names in it at all.

**`ExpType` is now checked rather than trusted.** Copied out of 3.0 by hand and
never compared with anything. `SkillNames` is where those names come from, and
the two agree once two things are stated: **the enum is offset by one**, because
the game's skill 0 is Mining and `ExpType` reserves 0 for the class level; and
`Choppin` is the game's word in its skill panels where `Chopping` is its word in
the list. **The game ships twenty skills and the enum names ten** — now a
recorded gap rather than a latent surprise.

**`QuestNameRepo` gained the join it never had.** `SceneNPCquestOrder`'s *n*th
entry is the **internal name** of the quest the *n*th row describes — the same
string `NpcRepo` carries — so the two join directly instead of by
`npc + dialogue index`. **Checked in both directions: 346 of 346**, and the two
extras are dialogue lines carrying a quest title without being quests. Pinned as
a test.

---

## The four aggregators

| | |
| --- | --- |
| `SourceRepo` | 3,654 sources for 1,736 items across ten routes |
| `ItemRepo` | 2,458 items — the far side of decision 78's closure |
| `EnemyRepo` | 410 monsters joined to five tables |
| `UsesRepo` | 1,944 uses across 647 items, the sources read backwards |

**Neither aggregator copies a display name it did not compute** (decision 160).

---

## The enemy group, verified against 3.0 row by row

3.0's own export is 1.19-era and matches 1.19's sections, so it compares directly.

| Repository | Differences | What they are |
| --- | ---: | --- |
| `DropTableRepo` | **0** over 49 | identical, obols included |
| `SubTableRepo` | **0** over 44 | identical |
| `DungeonEnemyRepo` | **0** over 49 | identical |
| `MapPortalsRepo` | **0** over 327 | identical |
| `EnemyTableRepo` | 5 over 364 | 4 crystal difficulties (112); 1 is 3.0 truncating a chance |
| `MapNameRepo` | 3 over 166 | 2 placeholder keys; 1 a genuine duplicate |
| `MapDataRepo` | 2 over 119 | both placeholder keys |
| `EnemyNavRepo` | 6 over 145 | **3.0 linked past the end of a card set and published `next: "Blank"`, a monster that does not exist** |
| `DetDropsRepo` | 4 over 823 | 2 crystal fix; 2 extra source rows from monsters the fork's export lacks |
| `BossDetailRepo` | 0 on stats | attacks differ by decision 113 |

**Boss attacks: 122 damage values kept against 3.0's 103.** 25 names cover 75.

**Reproducing 3.0's obol chances exactly, including the `(1 + Tasks[2][1][0]/20)`
multiplier at T=1, is what confirms the whole spliced-drop table.**

**Two things measured and deliberately not acted on.** `BossDetails`'s first row
holds **10 lists where every other row holds 7** — three extra damage lists,
identical to each other. Nothing in the bundle says what they are, so they are
unread rather than guessed at. And all 38 table-to-table links in `DropTables`
point at a mega-rare table; **a rare table feeding another rare one is a shape
`SubTableRepo` does not model, so it is reported as a problem rather than
propagated or silently dropped.**

---

## 3.0 defects corrected, measured

The pattern is worth more than any single row: **most of these fail silently and
produce plausible output.**

| | |
| --- | --- |
| `str.strip("$$NEWLINE$$")` takes a **character set** | 41 of 95 NPC head values lost their first letter |
| quest difficulty read as `diff[0]` | three quests at difficulty 10 published as 1 |
| `FishPoolRepo` keyed on the fish | six of twenty rows collided away |
| `HoleBuildingRepo` zipped 107 buildings against 106 orders | the odd one out vanished |
| `TaskShopDescRepo` keyed on the group index | **five of every six rows never reached the export** |
| a bare `return` inside `TaskUnlocksRepo`'s loop | would abandon the whole build. **No row on 1.20a trips it, so it never fired** |
| `next(filter(...))` in `StarSignsRepo` | raises `StopIteration` on a sign with no interface row |
| `GodInfoRepo` followed each row's `bonusIndex` | and copied another row's three bonus fields over the god's own |
| a colosseum enemy's quantity read from column 2 | column 2 is the platform |
| `ItemSetRepo` published a `The` set | 19 items that merely start with an article |
| `PetRepo` indexed four lists by unlock order | no bounds test; one at `unlockOrder - 1` |
| `LabBonusRepo`'s `12 + 11 + 1 - 1` | the `- 1` carried a comment saying it worked around 3.0's own reader |
| `ConstellationRepo`'s `1 + n - 12`, `- 23`, `- 34` | a table of row positions written as arithmetic, with a dead branch, **skipping the letter `F`** |
| `TalentTreeRepo`'s literal 615 | which is 41 classes times 15, and is derived now |
| `PostOfficeRepo` dropped any row not three wide | six five-wide rows, with the game's own comment *"Lava needs to fix this"* |

**`IslandInfo`'s first column is the literal `Sahara` on all 17 rows**, so it is
not read — **it identifies nothing, and repeating it would look like data.**
Column 6 reads `4.6.3` and `9.11` on two rows; 3.0 typed it numeric and **its own
numeric type swallowed both as -1**.

**A tome line's scaling number outside the five shapes 3.0 named is refused**,
because the shape decides how the score is computed.

## What the fork called the columns nobody has named

**Moved here from the model docstrings, 2026-08-30 (Task A44).** These were the
only record of them. A fork's field name is **weak evidence** — it is one reader's
guess, made from the same data and with no more of the game's own word behind it
than ours — but it is evidence, and the columns it names are the ones on
`reports/questions-for-the-developer.md`. Kept so that a name arriving from the
developer can be checked against what somebody else concluded.

| Section, column | The fork's name | What 4.0 publishes |
| --- | --- | --- |
| `TaskDescriptions` col 2 | `extraStr` | `x1` |
| `TaskDescriptions` col 4 | `descLine2` | `second_line` |
| `TaskShopDesc`, six unnamed | `number1`, `number2`, `number3`, `text1`, `text2`, `extraStr` | `x1`–`x6` |
| `IslandInfo` col 6 | `cloudsUnlocked`, typed numeric | `x1`, a string — two of 17 rows read `4.6.3` and `9.11` |
| `PetStats`, five unnamed | `petId`, `x1`–`x4`, `unlockOrder` | the same neutral names |
| `DropTable`'s own key | `subTable` | `name` — the relationship, not the thing |

**A second reader's names, recorded on the same footing** (2026-08-30, Task A47).
`idleon-efficiency` ships generated repositories for four of the tables ported in
the third batch. It is decision 76c's second opinion, and about a *shipped
table's columns* it has no more of the game's word behind it than the fork does,
so what 4.0 publishes is the neutral name and the question goes to the developer.

| Section, column | That project's name | What 4.0 publishes |
| --- | --- | --- |
| `NjEQ` col 1 | `itemId` | `x1` — it is 0..14 on hats and 0/1 on the hand slots |
| `NjEQ` cols 3, 4, 5 | `desc`, `filler`, and per-kind fields | `x2`–`x4` |
| `HoleFountUPG` col 2 | `uiPosition` | `x1`, two comma-separated numbers |
| `CosmoUpgrades` col 1 | `zero` | not carried — the literal `0` on all 33 rows |
| `EmperorBon`'s third list | `levelMappings` | `awardedAt`, and the two agree row for row |

**Two class names went with them and are not lost**: `FishingTKItem` and
`ACItem` are in `overrides/names/port_map.toml`'s rename table with the rest.

---

## Two findings about the tracker itself

**`_index_hint` matched literal integers only.** Nine ragged-section repositories
were reported as having every index verified; they had **no index detected at
all**, because they index through a `HoleOrder` enum. **No detection was read as
nothing to verify.** Measured properly, 5 of the 9 are blocked. Truly portable
was **60, not the 65 first reported.**

**Eight of the fork's 165 files disagree with the class inside them** (decision
156) — `DiscoveryRepo.py` holds `SpelunkingDiscoveryRepo`, and seven more. **Wrong
in both directions at once**, and it is why `TunnelRepo` read as unblocked.

**Why the old tracker said 39.** `survey` recorded 38 of 165 candidates and
**dropped 127 before any record**, through six unrecorded `continue`s — 51 already
ported, 34 depending on other repositories, 17 whose section is not a flat list,
12 reading two or more sections, 6 declaring none, 4 unresolvable. **It was stale
the other way too**: three of its 38 were already ported, because its
already-ported test matched *model module stems*.

**Three assertions in the earlier gap analysis were wrong, all the same
mistake — a plausible reading asserted without checking.** *"26 entries exist in
neither tree"* (all 39 are in the fork); *"`EnemyRepo` → `MonsterRepo`?"* (no —
`MonsterRepo` is `EnemyDetailsRepo`, 18 fields matching one for one);
*"`PostOfficeRepo` → `PostOfficeUpgradeRepo`?"* (no — it reads a different
section).

**A defect not fixed:** `tools/where_used` reports *"no rule reads
`HolesInfo[...]`"* for every index that **is** named, because the rules render an
annotated index as `HolesInfo[59 = BellBonuss]` and its pattern requires the
bracket to close after the digits.

---

## Two things thought blocked that were not

**`atkMoveMap` was never missing.** Recorded as "not extracted in 1.19" and
treated as blocked for most of a task. `addAtkMoveDef` is one of the registering
methods `extract/shims.py` already handles — **all 93 attack moves had been
sitting in `scripts.CustomMaps` since that shim was written.**

**Five ragged indices name themselves** (decision 159). No logic rule reads any
of them, so `rule` evidence was never going to arrive. `evidence = "content"`
unblocked `SushiRepo` and `TunnelRepo`.

---

## `f` is the game's blank

Not an artefact of reading the bundle: it ships
`"4th_Bucket! 1 2 3000 f Adds_yet_another_bucket…"` as one string. **196
occurrences across 8 sections, always where a number belongs.** `GemCostNum`
joined it, from the gem shop's unwritten rows.

**Widening `types.BLANK_WORDS` is a measured change of its own** (decision 157) —
every model in the tree shares it, and four of those sections are read by
repositories that already export.

---

## Jelly Operation and the 1.22 declarations

Measured 2026-09-27 on the 1.22 capture, `49a106e5ea60`, Steam build 25394689.

**`JellyUpgradeRepo`: 40 rows, all keyed, `Research[44]` placing every one.**
`Research[44]` is 100 entries: 0-39 permuted, then 40-99 each at its own
position. 25 of the 40 descriptions carry a substitution mark.

**`Research` went 44 -> 52 entries.** A rule reads 44 (`CanWeBuyUpg`, `UpgCost`),
47 (`RoG_BonusQTY`) and 50 (`SlotUnlocked`), all in `JellyOperation`; nothing
reads 45, 46, 48, 49 or 51, which are one written developer question.

| Capture | Problems before | Problems after |
| --- | ---: | ---: |
| 1.22 | 58 | **56** |
| 1.21 | 56 | **56**, the same 56 lines |

The two cleared: `GemShopRepo: duplicate key 'INSTA OPERATION'`, and
`ResGridSquares[5]` `}` on 19 rows against 21. The two new `}` rows are 185
`Cellular_Warfare` and 187 `Jelly_Operator_Linguistics`, read by
`JellyOperation.CellDMG` and `CurrencyMulti` as `1 + Grid_Bonus(t) / 100`; both
were `Name`/`desc` placeholders on 1.21. `covers` is a ceiling, and a held
reading carries its own capture's count -- 19 on 1.21, 21 on 1.22.

**`GemShopRepo`'s keyed export: 110 -> 111 entries, no key in common** with the
name-keyed one; every field unchanged. The row it adds is the 200-gem
`INSTA OPERATION`, which `Data:Gem shop` also gains. The 1.21 -> 1.22 comparison
of the keyed view reads **8 slots changed**, where the name keys read 6 added, 7
removed and 1 changed: a purchase moving between slots is now a change to both.

**Developer report regenerated on 1.22**: 69 save containers with a numbered
slot (was 59 on 1.21), 102 ids with no display name, 67 unreached ragged
entries, 7 written questions. `Research` save slots 16-18 are new there.
