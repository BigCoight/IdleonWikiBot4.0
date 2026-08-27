# The 3.0 port gap

Measured, not estimated. Re-measure before trusting it.

## The port gap from 3.0, measured 2026-08-25

**There are two 3.0 trees on disk, and every earlier number in these documents
measured the wrong one.**

| Tree | Repositories | Era |
| --- | ---: | --- |
| `Desktop/IdleonWork/IdleonWikiBot3.0` -- the maintainer's own | 120 | 2.28, no World 6/7 |
| `IdleonWork/IdleonWikiBot3.0-master` -- the fork | 165 | current |

The fork is a **strict superset by repository name** -- `set(own) - set(fork)` is
empty -- and it is what `docs/still-to-port.md` was always generated from. Eight
4.0 repositories exist only in the fork, so it was already the port source in
practice. Decision 53 states it.

It is **not** a superset by field. Measured across the 145 models both trees
share, exactly one is poorer in the fork: `NpcHead`, missing `birthWeight`,
`starSign` and `mothersMaidenName` -- the three fields decision 4 keeps by name.
Every other shared model is identical or richer.

### The rest of the unread tables worth having -- 2026-08-27

Eleven more, taking the game's own coverage from **150 of 310 to 161**.

| Repository | Table(s) | Rows | What it is |
| --- | --- | ---: | --- |
| `MapSceneRepo` | `MapMainNPC`, `MapAFKtargetSide`, `SceneTransitions`, `SceneNPCnodes` | 327 | Each map's NPC, its side target and where it leads. 270 maps have an NPC, 303 exits, 3 of them to a destination the game does not name |
| `MainQuestRepo` | `MainQuests` | 56 | Three lists per NPC, none of them named anywhere |
| `AccountWideQuestRepo` | `AccountWideQuests` | 95 | Quests that count once for the whole account |
| `SteamAchievementRepo` | `AchSteam2Reg` | 130 | Which of the game's 420 achievements each Steam one comes from |
| `SteamAchieveRepo` | `SteamAchieves` | 61 | Sixty-one rows of four numbers, deliberately **not** joined to the mapping above -- 130 against 61 lines up nowhere |
| `RoyalResourceRepo` | `RoyalResources` | 80 | Four numbers a row and not one word in the table |

**`QuestNameRepo` gained the join it never had.** `SceneNPCquestOrder` is 349
long -- the same as the quest-info table -- and its *n*th entry is the
**internal name** of the quest the *n*th row describes. That is the same string
`NpcRepo` carries on a quest, so the two tables join directly instead of by
`npc + dialogue index`.

**Checked in both directions: 346 of 346 of the dialogue's quests are named by
the order table**, and the two extras are exactly the two dialogue lines found
at the start of this task that carry a quest title without being quests --
Scripticus's `Git Gud` and Desert Davey's task-board introduction. Pinned as a
test.

`QuestsToRECLAIM` names the **40** quests that can be handed in again, which is
now a field rather than a table nobody read.

**Export: 150 repositories, 652 files, 32 problems.** 182 unnamed columns in 51
tables now reach the developer, from 169 in 47.

### Eleven tables nothing had read, now read -- 2026-08-27

The sweep below found 177 tables no repository declared. Eleven were worth
having, and porting them took the game's own coverage from **133 of 310 to 150**.

| Repository | Table(s) | Rows | What it is |
| --- | --- | ---: | --- |
| `ArmoryUpgradeRepo` | `ArmoryUpg` | 83 | The Armory's upgrades -- **the exact `TieredUpgrade` shape** already built three times |
| `VialRepo` | `AlchemyVialItems`, `...PCT`, `AlchemyVialQTYreq` | 86 | What each vial is brewed from and how often it works. A gap *inside* a ported area |
| `OccurrenceRepo` | `Occurrences` | 43 | Named secrets and their riddles. 37 of the 80 rows are the game's `Name` padding |
| `GameClassRepo` | `ClassFamilyBonuses`, `ClassAccountBonus`, `ClassPromotionChoices`, `ClassNames` | 42 | The class tree: family bonus, account bonus, and what each promotes into |
| `SkillRepo` | `SkillNames`, `SkillDescriptions` | 20 | The game's own skill list and panel labels |
| `WorshipRepo` | `WorshipBASEinfos`, `WorshipMapType` | 8 | The totems and the maps they stand on |
| `GuildTaskRepo` | `GuildGPtasks` | 20 | What the guild sets and what it pays |
| `ExoticMarketRepo` | `MarketExoticInfo` | 60 | Beside the ported Night Market |
| `OrbletMarketRepo` | `OrbletMarket` | 10 | The third market |
| `MineheadUpgradeRepo` | `MineheadUPG` | 30 | The `SushiStationUpgrade` shape |
| `TowerTraitRepo` | `TDtraits` | 9 | Tower-defence traits |

**Export: 144 repositories, 627 files, 40,511 keyed rows, 32 problems.**

**`ExpType` is now checked rather than trusted.** It was copied out of 3.0 by
hand and had never been compared with anything. `SkillNames` is where those
names come from, and the two agree exactly once two things are stated: the enum
is offset by one, because the game's skill 0 is Mining and `ExpType` reserves 0
for the class level; and `Choppin` is the game's word in its skill panels where
`Chopping` is its word in the list. **The game ships twenty skills and the enum
names ten**, which is now a recorded gap rather than a latent surprise.

**Two repositories read tables 1.19 has not got** -- `ArmoryUpg` and
`OrbletMarket` are World 7 and the capture predates them. The registry test runs
against both captures now and skips what a capture does not have, which is what
the export already did.

**36 more unnamed columns reach the developer**, 133 in 39 tables to 169 in 47:
every column in the eleven that could not be proved keeps a neutral name.

### The port number measures 3.0, not the game -- 2026-08-27

**82% ported is 82% of what 3.0 could see.** Measured after the port finished:

| | Count |
| --- | ---: |
| Tables the extractor writes | **310** |
| Tables a repository reads | **133** |
| Tables nothing reads | **177** |
| Of those, never within 3.0's reach either | **168** |

3.0's `CodeReader` names **131** tables. So 4.0 already reads more of the game
than 3.0 ever could, and finishing the port finishes 3.0's coverage rather than
the game's. `docs/unread-sections.md` lists all 177, ranked, with a width hint
against existing models -- regenerate with `tools/unread_sections`.

Plenty of the 177 is interface scaffolding. What is not, on a first read:

| Table(s) | Rows | Why it looks worth having |
| --- | ---: | --- |
| `ArmoryUpg` | 83 | Ten columns and the tooltip marker -- **the exact `TieredUpgrade` shape** already built for the Grimoire, Tesseract and Vault |
| `AlchemyVialItems`, `...PCT`, `AlchemyVialQTYreq` | 86, 86, 14 | What each vial is brewed from, its chance and its level thresholds. A gap *inside* a ported area: `BubbleRepo` has the vials' text and not this |
| `Occurrences` | 80 | A whole content system with descriptions -- `Bored_Tree ... Found_in_World_1, where boredom meets bean` |
| `MarketExoticInfo`, `OrbletMarket` | 80, 10 | Two more markets beside the ported `MarketInfoRepo` |
| `ClassFamilyBonuses`, `ClassAccountBonus`, `ClassPromotionChoices`, `ClassSpecializeSkills` | 42-48 | The class tree and its bonuses. `TalentTreeRepo` carries the talent tabs and nothing carries this |
| `SkillNames`, `SkillDescriptions` | 24, 24 | The game's own skill names, which would replace the `ExpType` enum copied from 3.0 by hand |
| `WorshipBASEinfos`, `WorshipInfo`, `WorshipNODESnETC`, `WorshipMapType` | 8 each | The whole worship system |
| `MineheadUPG` | 30 | Minehead upgrades, the `SushiStationUpgrade` shape |
| `RoyalResources`, `GuildGPtasks`, `TDtraits`, `RiftStuff`, `Dungeon3Jobs`, `BugNestInfo` | 80, 26, 9, 7, 18, 15 | One system each, none modelled |
| `MainQuests`, `AccountWideQuests`, `QuestsToRECLAIM`, `SceneNPCquestOrder` | 56, 95, 40, 349 | Quest ordering and kind, which `NpcRepo` does not carry |
| `MapMainNPC`, `SceneTransitions`, `MapAFKtargetSide` | 327 each | Per-map metadata |
| `AchSteam2Reg`, `SteamAchieves` | 130, 61 | The Steam achievement mapping beside the ported `AchievementRepo` |
| `PatchNotesInfo` | 20 | The game's own patch notes |

### Coverage of the port itself, final for this task -- 2026-08-27

**130 of 159 -- 82%**, from 75 of 160 (47%) when the task began.

| Bucket | Count |
| --- | ---: |
| Ported under the same name | 119 |
| Renamed, evidenced by a shared section | 11 |
| Dropped, or moved to `overrides/` | 6 |
| Outstanding | 29 |
| **Total in the fork** | **165** |

**Export: 133 repositories, 585 files, 31 problems.**

**Every repository that can be ported is ported.** The 29 outstanding are not
work anybody has left undone; each waits on an answer:

| Why | Count |
| --- | ---: |
| Reads a ragged-section index nobody has named | 24 |
| Behind one of those | 3 (`NinjaItemRepo`, `SummonEnemyRepo`, `TalentTreeRepo`'s siblings) |
| Not a parsed section -- transcribed from the bundle's actor setup | 2 (`OrionMegafeatherRepo`, `PoppyMegafishRepo`) |

The 24 read 8 unnamed `HolesInfo` indices, 19 `Spelunky` ones and a handful in
`NinjaInfo` and `SummonEnemies`. **The logic cannot name them**: `_rules.json`
reads 16 `HolesInfo` indices and every one is already in the override, and none
of the unnamed ones appears at all. They are developer questions.

### Two things thought blocked that were not

**`atkMoveMap` was never missing.** It was recorded as "not extracted in 1.19"
and treated as blocked for most of this task. The bundle reads
`nb.atkMoveMap = new l, nb.addAtkMoveDef("BLAH", {...})`, and `addAtkMoveDef` is
one of the registering methods `extract/shims.py` already handles -- so all 93
attack moves have been sitting in `scripts.CustomMaps` since that shim was
written. `ActiveTalentRepo` needed no extractor change at all.

**Five ragged indices name themselves.** `Research[30]` is 63 sushi names and
`[36]` their unlock descriptions; `Spelunky[6]`, `[7]` and `[14]` are 15 tunnel
names, boss depths and lore lines. No logic rule reads any of them, so `rule`
evidence was never going to arrive. They are recorded with
`evidence = "content"` -- a kind this project did not have before -- and each
carries a note saying what its contents are. That unblocked `SushiRepo` and
`TunnelRepo`.

### The four aggregators

| | |
| --- | --- |
| `SourceRepo` | 3,654 sources for 1,736 items across ten routes |
| `ItemRepo` | 2,458 items -- the far side of decision 78's 14-repository closure |
| `EnemyRepo` | 410 monsters joined to five tables |
| `UsesRepo` | 1,944 uses across 647 items, the sources read backwards |

Neither aggregator copies a display name it did not compute. 3.0's `UsesRepo`
stored rendered strings like `"Boxing Gloves Recipe"` beside every reference.

### 3.0 defects corrected, measured

| | |
| --- | --- |
| `str.strip("$$NEWLINE$$")` takes a *character set* | 41 of 95 NPC head values lost their first letter. 37 restored; the four reading `ee` rolled fresh, because Lee, Nee and Wee are all real |
| quest difficulty read as `diff[0]` | three quests at difficulty 10 published as 1 |
| `FishPoolRepo` keyed on the fish | two pools list one fish in all four slots; six of twenty rows collided away |
| `HoleBuildingRepo` zipped 107 buildings against 106 orders | the odd one out vanished |
| `TaskShopDescRepo` keyed on the group index | five of every six rows never reached the export |
| a bare `return` inside `TaskUnlocksRepo`'s loop | would abandon the whole build |
| `next(filter(...))` in `StarSignsRepo` | raises `StopIteration` on a sign with no interface row |
| `GodInfoRepo` followed each row's `bonusIndex` | and copied another row's three bonus fields over the god's own |
| a colosseum enemy's quantity read from column 2 | column 2 is the platform; the quantity is column 1 |
| `ItemSetRepo` published a `The` set | 19 items that merely start with an article |
| a vial paired with the quantity run | came out as `Copper` times `OrangeBrew` |
| `PetRepo` indexed four lists by unlock order with no bounds test | one of them at `unlockOrder - 1` |
| `LabBonusRepo`'s `12 + 11 + 1 - 1` | whose `- 1` carried a comment saying it worked around 3.0's own reader |
| `ConstellationRepo`'s `1 + n - 12`, `- 23`, `- 34` | a table of row positions written as arithmetic, with a dead branch, skipping the letter `F` |
| `TalentTreeRepo`'s literal 615 | which is 41 classes times 15, and is derived now |

### `f` is the game's blank

Not an artefact of reading the bundle: it ships
`"4th_Bucket! 1 2 3000 f Adds_yet_another_bucket_at_the_Well!"` as one string.
196 occurrences across 8 sections, always where a number belongs. `GemCostNum`
joined it, from the gem shop's unwritten rows.

### Coverage, measured 2026-08-27 after the two-section batch (superseded)

**93 of 160 -- 58%**, from 89 (56%), 81 (51%) and 75 (47%). 67 outstanding.
`DungeonPassiveRepo`, `IslandInfoRepo`, `StarSignRepo`, `TomeRepo` -- the
repositories that read two sections side by side, where the second is a
different table describing the same things from another angle and the join is
the whole of the port.

**Export: 96 repositories, 428 files, 32,536 keyed rows, 24 problems** -- the
same 24, so these four added none.

| | |
| --- | --- |
| `StarSignsRepo` looked its interface rows up with `next(filter(...))` | which raises `StopIteration` and ends the build. A sign with no interface row now keeps its bonuses and reports the gap |
| `IslandInfo`'s first column | is the literal `Sahara` on **all 17 rows**, so it is not read -- it identifies nothing, and repeating it would look like data |
| `IslandInfo` column 6 | reads `4.6.3` and `9.11` on two rows. 3.0 typed it numeric and called it `cloudsUnlocked`; its own numeric type swallowed both as -1 |
| a tome line's scaling number | outside the five shapes 3.0 named is refused, because the shape decides how the score is computed |

### The ragged-section repositories were not as portable as first reported

**Correcting an earlier measurement in this file.** Nine ragged-section
repositories were reported as having every index verified. They have **no index
detected at all**: `tools/port_coverage`'s `_index_hint` finds indices with
`\w+\[(\d+)\]`, which matches literal integers only, and these nine index in
through a `HoleOrder` enum. No detection was read as nothing to verify.

Measured properly against `overrides/section_indexes.toml`, **5 of the 9 are
blocked** on 8 `HolesInfo` indices nobody has named:

| Repository | Indices it reads that nothing names |
| --- | --- |
| `MonumentRepo` | 30, 31, 32 |
| `StudyRepo` | 68, 69 |
| `BellImprovementRepo` | 60 |
| `HarpStringsRepo` | 45 |
| `MeasurementRepo` | 54 |
| `CosmoUpgradeRepo` (two-section group) | 56 |

**The logic cannot name them.** `_rules.json` reads exactly 16 `HolesInfo`
indices -- 21, 33, 37, 40, 42, 47, 50, 52, 55, 59, 61, 62, 63, 67, 70, 71 -- and
every one is already in the override. None of the 8 appears at all, so these are
developer questions rather than work.

A second defect found alongside: `tools/where_used` reports "no rule reads
`HolesInfo[...]`" for every index that *is* named, because the rules render an
annotated index as `HolesInfo[59 = BellBonuss]` and its pattern requires the
bracket to close after the digits. Not fixed here.

**Truly portable now: 60**, not the 65 first reported.

### Coverage, measured 2026-08-27 after the task tables (superseded)

| Bucket | Count |
| --- | ---: |
| Ported under the same name | 82 |
| Renamed, evidenced by a shared section | 7 |
| Dropped (decision 3) | 5 |
| Outstanding | 71 |
| **Total in the fork** | **165** |

**89 of 160 -- 56%**, from 81 (51%) and 75 (47%). Eight repositories, plus one
point recovered from a defect in the tracker itself.

The eight are the tables whose sections nest their rows: `ChapterRepo`,
`DiscoveryRepo`, `PetStatRepo`, `PostOfficeRepo`, `TaskDescriptionRepo`,
`TaskShopDescRepo`, `TaskUnlocksRepo`, `WeeklyShopRepo`. The group's position is
the only thing saying which world, tunnel, shop or chapter a row belongs to, so
every row now carries its group rather than leaving it implicit in the export's
ordering.

**Rows 3.0 discarded, measured and kept**

| | |
| --- | --- |
| `PostOfficeRepo` dropped any row not three wide | exactly one five-wide row per box, six in total, with the comment "Lava needs to fix this" |
| `TaskShopDescRepo` keyed on the group index and passed the whole group to a twelve-field model | five of every six rows never reached the export; all 48 are there |
| `TaskUnlocksRepo` had a bare `return` inside its loop | hitting it abandons the build, losing every later world. No row on 1.20a trips it, so it never fired |
| `PetStats` group 9 | 30 rows of four columns past the eight worlds. Left unread and asked about, rather than forced into a six-column model |

**Export: 92 repositories, 411 files, 32,301 keyed rows, 24 problems.** The four
new problems are all real: the one 14-wide `TaskDescriptions` row
(`Achievement_Hunter`, missing its third column), two task names used twice, and
the unread ninth `PetStats` group.

**The unnamed-column sweep grew from 74 columns in 21 tables to 93 in 26**,
which is the intended direction: the new models name what they can prove and
leave the rest neutral, and every neutral one reaches
`docs/questions-for-the-developer.md` with its section, column number and six
sampled values.

### The tracker was counting eight repositories under the wrong name

Decision 156. `port_coverage` keys rows on the fork's **file stems** and
resolves dependency edges on **class names**; 8 of the fork's 165 files
disagree:

| File | Class inside it |
| --- | --- |
| `TaskDescriptionsRepo.py` | `TaskDescriptionRepo` |
| `LegendTalentRepo.py` | `LegendTalentsRepo` |
| `ChapterRepo.py` | `SpelunkingChapterRepo` |
| `DiscoveryRepo.py` | `SpelunkingDiscoveryRepo` |
| `ElixirRepo.py` | `SpelunkingElixirRepo` |
| `TunnelRepo.py` | `SpelunkingTunnelRepo` |
| `UpgradeRepo.py` | `SpelunkingUpgradeRepo` |
| `NPCNoteRepo.py` | `NpcNoteRepo` |

A candidate carries both names now. It was wrong in both directions at once --
`TaskDescriptionsRepo` read as outstanding while the 4.0 `TaskDescriptionRepo`
counted as a repository with no source -- and it is why `TunnelRepo` appeared
unblocked when it waits on `DiscoveryRepo`.

### Coverage, measured 2026-08-26 after the structured sections (superseded)

| Bucket | Count |
| --- | ---: |
| Ported under the same name | 74 |
| Renamed, evidenced by a shared section | 7 |
| Dropped (decision 3) | 5 |
| Outstanding | 79 |
| **Total in the fork** | **165** |

**81 of 160 -- 51%**, from 75 of 160 (47%). The six are the repositories whose
sections the extractor already hands over structured, so 3.0's regular
expressions over section text had nothing left to do: `CardBonusRepo`,
`CardSetBonusRepo`, `EtcBonusRepo` (three identical bodies in 3.0, one shared
base here), `SlabItemSortRepo`, `ArenaBonusRepo` and `DungeonTraitRepo`. Two are
evidenced renames -- `DungTraitRepo` -> `DungeonTraitRepo`, spelling `Dungeon`
out as three earlier ports did, and `EctBonusRepo` -> `EtcBonusRepo`, where the
transposition was 3.0's and the game's section is `IDforETCbonus`.

Verified by id against the fork's own export: **181 shared ids across the three
bonus tables, one difference** -- `IDforETCbonus` id 2, `% DROP CHANCE` renamed
to `% DROP RATE` since the fork's 2.28 capture. 40 ids are new.

**Three 3.0 defects corrected rather than reproduced**, each measured:

| | |
| --- | --- |
| `ArenaBonusRepo` called `.title()` on every description | `UNLOCKS_3RD_MOB` was published as `Unlocks 3Rd Mob`. The game writes these in capitals and 4.0 keeps them; casing is presentation |
| `SlabItemSortRepo`'s duplicate guard read `cls.contains(line[0])` | `line` is the item name, so it asked whether any item starting with `C` had been seen. Harmless -- all 1,925 names are distinct -- but it guarded nothing |
| Two wrapper models carrying one field each | `DungTrait{name}` and `QtylessComponent{item}` put `[{"name": "+5 Max HP"}]` and `{"item": {"item": "Copper"}}` trees in the export to carry strings |

The nine dungeon trait sets, their names and their rank requirements were nine
hand-written blocks of Python in 3.0 and are now
`overrides/dungeon_traits.toml`. The cut is made from consecutive counts rather
than written-down slice boundaries, and the total is checked against the
section's length on every run -- a trait added to the game shifts every later
set, and publishing nine sets whose contents have all moved by one is the silent
failure that guards against.

### What is actually blocking the rest, measured 2026-08-26

Of the 85 outstanding before this batch, **only 20 were blocked on an unknown**:

| | Count |
| --- | ---: |
| Ragged section, at least one index read on evidence weaker than a named function | 18 |
| Behind those, transitively (`NinjaItemRepo`, `SummonEnemyRepo` via `SummonEnemyBonusRepo`) | 2 |
| **Not blocked on anything -- the port is the work** | **65** |

By section, naming the indices of `Spelunky` alone would unblock **7**
repositories, `HolesInfo` 6 of its 14, `NinjaInfo` 3.

Two entries in this table were wrong and are corrected. `ActiveTalentRepo`'s
`atkMoveMap` is **not** missing: it is `scripts.CustomMaps.atkMoveMap`, built by
repeated `addAtkMoveDef(...)` calls, and the section's `get` is one of the 353
recorded extraction failures -- `UnsupportedConstruct: <call_expression>`, the
same construct `scripts.DialogueDefinitions` already handles. `ButtonBonusRepo`'s
`ButtonBonuses` is not a table at all: it is the literal `"Button_BonusPerTime"`
inside a formula, `c.asNumber("2 3 2 2 4 5 4 25 5".split(" ")[0|t])`.

**Two defects in `tools/port_coverage` itself**, found while measuring the
closure and not yet fixed. It keys its rows on the fork's *file stems* but
resolves dependency edges on *class names*, and two never match: `NPCNoteRepo.py`
holds `NpcNoteRepo`, and `DiscoveryRepo.py` holds `SpelunkingDiscoveryRepo`. So
those two edges dangle silently -- `TunnelRepo` reads as unblocked when it waits
on `DiscoveryRepo`. Measured with the aliases resolved and the dropped
`NpcNoteRepo` excluded, **`ItemRepo` is 13 repositories away, not 14.**

### Coverage after the enemy group (superseded)

| Bucket | Count |
| --- | ---: |
| Ported under the same name | 70 |
| Renamed, evidenced by a shared section | 5 |
| Dropped (decision 3) | 5 |
| Outstanding | 85 |
| **Total in the fork** | **165** |
| New in 4.0, no source counterpart | 3 |

**75 of 160 -- 47%**, from 65 of 160 (41%) after the item batch and 58 (36%)
before it. The ten are decision 58's enemy group: `DropTableRepo`,
`EnemyTableRepo`, `SubTableRepo`, `BossDetailRepo`, `EnemyNavRepo`,
`MapDataRepo`, `DungEnemyRepo` (ported as `DungeonEnemyRepo`, the fifth
evidenced rename), `DetDropsRepo`, `MapNameRepo` and `MapPortalsRepo`. The
three with no counterpart are still `AssetRepo`, `GuildIconRepo` and
`TitanRepo`.

Outstanding, by what makes it hard:

| Group | Count |
| --- | ---: |
| Indexed into a ragged section | 27 |
| Depends on other repositories | 23 |
| Section is not a flat table | 14 |
| Reads more than one section | 9 |
| Field mapping cannot be trusted | 6 |
| Not a parsed section (hand-authored constants) | 3 |
| Section is not available in 1.19 | 2 |
| Custom parsing | 1 |

The generator can emit **none** of them: `tools/port --write` produces 0. Every
remaining repository needs a hand port.

**`ItemRepo` is 14 repositories away, from 19.** Measured through the whole
dependency closure, which is 38 repositories including `ItemRepo` itself; five
of the ten just ported are in it. What is left: `SourceRepo` and its
`AnvilRepo`, `CustomSourceRepo`, `GemShopRepo`, `NpcRepo`, `NpcHeadRepo`,
`NpcNoteRepo`, `QuestNameRepo`, `PostOfficeRepo`, `TaskUnlocksRepo`,
`VendorRepo`, plus `ItemSetRepo` and `SlabItemSortRepo`. The NPC group is now
the thing in the way, which is what decision 58 said it would be.

### The enemy group, verified against 3.0 row by row

3.0's own `exported/repo/` is a 1.19-era export -- 327 maps, 49 drop tables,
364 monster drop lists, all matching 1.19's sections -- so it compares directly.

| Repository | Differences | What they are |
| --- | ---: | --- |
| `DropTableRepo` | **0** over 49 keys | identical, obols included |
| `SubTableRepo` | **0** over 44 keys | identical |
| `DungeonEnemyRepo` | **0** over 49 keys | identical |
| `MapPortalsRepo` | **0** over 327 keys | identical |
| `BossDetailRepo` | 0 on stats | attacks differ by decision 113 |
| `EnemyTableRepo` | 5 over 364 keys | 4 crystal difficulties (decision 112); 1 is 3.0 truncating `Key5`'s chance from 1.333334e-05 to 1.33333e-05 |
| `MapNameRepo` | 3 over 166 keys | 2 are the placeholder keys `Z` and `Filler` (decision 9); 1 is `PlayerSelect`, a genuine duplicate where 4.0 keeps the first and 3.0 the last |
| `MapDataRepo` | 2 over 119 keys | both placeholder keys, `Filler` and `Nothing` |
| `EnemyNavRepo` | 6 over 145 keys | 3.0 linked past the end of a card set and published `next: "Blank"`, a monster that does not exist |
| `DetDropsRepo` | 4 over 823 keys | 2 are the crystal fix; 2 are 8 extra source rows from 7 monsters 4.0's `MonsterRepo` has and the fork's export does not |

**Boss attacks: 122 damage values kept against 3.0's 103.** 25 names cover 75 of
them. 3.0 keyed attacks by name and padded the unknowns with the word `filler`,
so the duplicates collided; `Boss4A` published 2 of the 7 the game ships.

**The engine splices 26 drops in after load**, found in the 1.20 bundle and
recorded with their byte offsets in `overrides/drop_inserts.toml`: 18 obols into
`DropTable1`-`8`, `14`-`16` and `SuperDropTable1`-`3`; `Crystal1` and `Crystal2`
from the World 1 and 2 bosses at all three difficulties; two `SmithingRecipes4`
rows onto `pincermin` and `thermostat`. Reproducing 3.0's obol chances exactly,
including the `(1 + Tasks[2][1][0]/20)` multiplier at T=1, is what confirms the
whole table.

**Two things measured and deliberately not acted on.** `BossDetails`'s first row
holds **10 lists where every other row holds 7** -- three extra damage lists,
identical to each other, past the three difficulties the section otherwise
describes. Nothing in the bundle says what they are, so they are unread rather
than guessed at. And all 38 table-to-table links in `DropTables` point at a
mega-rare table; a rare table feeding another rare one is a shape
`SubTableRepo` does not model, so it is reported as a problem rather than
propagated or silently dropped.

### Why the old tracker said 39

`survey` recorded 38 of 165 candidates and dropped **127 before any record**,
through six unrecorded `continue`s:

| Dropped silently because | Count |
| --- | ---: |
| Already ported | 51 |
| Depends on other repositories | 34 |
| Section is not a flat list of string rows | 17 |
| Reads two or more sections | 12 |
| Declares no section | 6 |
| Section alias unresolvable, or not extracted | 4 |

It was stale the other way too: three of its 38 entries were already ported. Its
already-ported test matched *model module stems*, and `repos/world4/
territory_fight_repo.py` and `repos/world7/orion_upgrade_repo.py` each hold two
repository classes -- which is also a breach of the one-repository-per-file rule
in `coding_style.md`, and is worth fixing on its own.

Three assertions in the earlier gap analysis were wrong, all the same mistake --
a plausible reading asserted without checking. "26 entries exist in neither tree"
(all 39 exist in the fork); "`EnemyRepo` -> `MonsterRepo`?" (no -- `MonsterRepo`
is `EnemyDetailsRepo`, 18 fields matching one for one); "`PostOfficeRepo` ->
`PostOfficeUpgradeRepo`?" (no -- `PostOfficeUpgradesRepo` exists in the fork under
that name, and `PostOfficeRepo` reads a different section).

### Export counts, re-measured

Re-measured 2026-08-26, after the enemy group: **78 repositories, 352 files,
29,944 rows, 29,304 keyed, 20 problems.** After the item batch and before this:
68 repositories, 307 files, 27,471 rows, 27,204 keyed, 19 problems.

`AssetRepo` is 17,936 of the rows and `SpecificItemRepo` a further 2,441; the
other 76 repositories are 9,567 between them.

The one new problem is real: `PlayerSelect` names two of the game's map slots,
so `MapNameRepo` keeps the first and reports it. Of the other 19, 14 are the
same genuine duplicate names as before and 5 count the 41 items whose `typeGen`
no model claims (decision 79).

Export shape, measured for the release flag: 1.19 exported with the old code and
the new, key shapes compared across all 78 `repo/` files. **Ten files are new
and zero files present in both changed shape**, so `format` stays false.
