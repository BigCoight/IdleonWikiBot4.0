---
task: 68
bump: minor
format: true
renderer: false
---
- **`reports/repo-overlap.md`** sweeps every pair of repositories and sorts each
  overlap into five kinds, so the handful worth joining can be told from the
  hundreds that are not. On 1.20d: **620 pairs at 90% key containment or better
  -- 6 same identity, 10 already embedded, 105 subset, 0 shared input, 499
  coincidence.** Written by `core.tools.reports.repo_overlap`.
- **`already embedded` is the kind that took two attempts to see.** A third pass
  reads the built rows and finds **14 repositories whose rows are already a
  *field* of another's** -- `RecipeRepo` is `ItemRepo.recipe`, `CardRepo` is
  `SpecificItemRepo.cardData`, four more sit inside `EnemyRepo`. On keys those
  read as subsets, and a subset says *cross-reference, do not join*, which is
  exactly backwards: the join is done and the parent is already there. The
  report records how many rows the carrier does **not** reach, which is what
  decides whether the carried repository still needs publishing -- 6 of the 14
  are complete, and `TalentRepo` carrying 92 of `ActiveTalentRepo`'s 93 is why
  that file stays.
- **500 of the 620 are positions inside positions, and that is the main result.**
  A repository keyed by a bare number shares every key of any shorter one, so
  most of the overlap corpus means nothing by construction. The four pairs with
  *identical* numeric keys -- `ArenaBonus`/`RiftTask`, `CarryCapacity`/
  `OrionUpgrade`, `SummonUnit`/`Worship`, `BellBonus`/`TaskUnlocks` -- are named
  as coincidences so nobody stops on them again.
- **The sweep runs a second time on names, and that pass found what mattered.** A
  key comparison cannot see two repositories that describe the same things and
  key them differently: the talent table keys by position and the attack moves by
  the move's name, **92 of the 93 moves are a talent**, and the two share not one
  key. The first version of this report called that family unrelated.
- **Two new parent repositories, and nothing is removed to make room for them.**
  Every table a parent joins is still published exactly as it was, because a
  reader holding one key wants that table and a consumer importing it by name
  must keep working.
- **`MapRepo`** joins the four tables that describe a map -- names, portal costs,
  the scene tables, the monster -- and keys them by the map's own internal name
  instead of by an index none of the files explained. 165 keyed rows, 327
  ordered. `MapNameRepo`, `MapPortalsRepo`, `MapSceneRepo` and `MapDataRepo` all
  stay.
- **That the map tables share an index is established, not assumed.** The game's
  own code reads `MapAFKtarget.indexOf(<monster>)` straight into
  `MapDetails[that]`; the 7 maps `MapName` calls a Town are exactly the 7 with no
  AFK monster; and **64 rows** of `MapMainNPC` name an NPC whose actor is
  compiled into the map file `MapName` gives. Each holds at offset zero and at no
  neighbouring offset. The evidence is in
  `overrides/names/repo_identity.toml`.
- **`TalentRepo` is now the parent, and the old one is `TalentDetailRepo`** --
  whose exported rows are byte-identical to what `TalentRepo` published before.
  The parent carries the talent table, the attack move and the enhancement as
  `detail`, `active` and `enhancement`, each whole. All three sources stay.
- **The item trio is cross-referenced and deliberately left as three files.**
  `ItemRepo`, `ItemDetailRepo` and `SpecificItemRepo` hold three different sets
  of fields about the same 2,461 items, and the last two **disagree in 408
  places** -- `displayName` on 280 rows, every one a card, and `Type` on 128.
  Each now says what the other two hold and which is the answer where they
  differ. The maintainer's call, with a parent built and withdrawn.
- **`OwlUpgrade` gains `bonus`**, the short bonus text `FeatherRepo` alone read
  -- so the two owl repositories no longer drop a column their own section
  carries. **`Bubble` gains `chance`**, the vials' brew chance, which was
  reachable only from `VialRepo`. **`Pet` gains `world` and `displayName`.**

**How `format` was measured.** The same capture exported with the old code and
the new. **No file removed.** Two added: `MapRepo` and `TalentDetailRepo`. Five
surviving files changed: `BubbleRepo` (+`chance`), `PetRepo` (+`displayName`,
+`world`), `OrionUpgradeRepo` and `PoppyUpgradeRepo` (+`bonus`), and
`TalentRepo`, whose `description` and `bonus` now sit inside its `detail` block
-- reachable unchanged from `TalentDetailRepo`, which is byte-identical to the
old file. **That last one is the only breaking change in the set**, and it is a
rename with the old shape still published beside it. No value moved on any field
that already existed.

**`renderer` is false**: nothing here touches the logic renderer.

**What was measured and left alone.** 620 pairs examined, two parents built.
`AssetRepo` shares a name with 28 other repositories and none is a join: a
picture is named after what it depicts, which is a reference.
`SteamAchievementRepo` inside `AchievementRepo` and `AccountWideQuestRepo` inside
`QuestNameRepo` are subsets, so they are cross-references. 11 of the 12 sections
read by more than one repository are read by repositories with **not one key in
common**, which is the measurement of how weak shared input is as a signal. And the
14 embedded relationships are a parent already existing rather than a job
outstanding -- they are named in the report so the next reader does not build
one that is there.
