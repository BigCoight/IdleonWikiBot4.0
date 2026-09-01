---
task: 68
bump: minor
format: true
renderer: false
---
- **`reports/repo-overlap.md`** sweeps every pair of repositories and sorts each
  overlap into four kinds, so the handful worth merging can be told from the
  hundreds that are not. On 1.20d: **586 pairs at 90% key containment or better
  -- 7 same identity, 113 subset, 0 shared input, 466 coincidence.** Written by
  `core.tools.reports.repo_overlap`.
- **466 of the 586 are positions inside positions, and that is the main result.**
  34 repositories key by a bare number, and any two of those share every key of
  the shorter one. Four fifths of the overlap corpus means nothing by
  construction, and the four pairs with *identical* numeric keys --
  `ArenaBonus`/`RiftTask`, `CarryCapacity`/`OrionUpgrade`, `SummonUnit`/`Worship`,
  `BellBonus`/`TaskUnlocks` -- are named as coincidences so nobody stops on them
  again.
- **The sweep runs a second time on names, and that pass found every family
  worth merging.** A key comparison cannot see two repositories that describe
  the same things and key them differently: the talent list keys by position and
  the attack moves by the move's name, **92 of the 93 moves are a talent**, and
  the two share not one key. The first version of this report called that family
  unrelated.
- **A talent is one row.** `Talent` gains `active` and `enhancement`, joined from
  the attack-move table by name and the enhancement table by talent id.
  `TalentEnhancementRepo` is no longer written out; `ActiveTalentRepo` still is,
  because one of its 93 rows matches no talent and a merge that loses a row is
  not a merge.
- **A map is one row.** `MapRepo` joins the four tables that describe a map and
  keys them by the map's own name instead of by an index none of the files
  explained. `MapNameRepo`, `MapPortalsRepo` and `MapSceneRepo` are no longer
  written out. `MapDataRepo` is untouched: it keys by monster and answers the
  mirror-image question.
- **That the map tables share an index is established, not assumed.** The game's
  own code reads `MapAFKtarget.indexOf(<monster>)` straight into
  `MapDetails[that]`; the 7 maps `MapName` calls a Town are exactly the 7 with no
  AFK monster; and **64 rows** of `MapMainNPC` name an NPC whose actor is
  compiled into the map file `MapName` gives. Each holds at offset zero and at no
  neighbouring offset.
- **`MonsterRepo` is no longer written out.** `EnemyRepo` already embedded the
  whole monster row as `details`, identically in **409 of 409** rows, so the file
  was 199 KB of the same bytes under a second name.
- **One `Owlz` table instead of three.** `FeatherRepo` published all 29 rows and
  `OrionUpgradeRepo`/`PoppyUpgradeRepo` published the same 29 split in two, with
  better column names. `FeatherRepo` is removed and the column it alone read
  moves onto the pair as `bonus`.
- **The vials are published once.** All 86 were already `BubbleRepo` rows -- the
  vial group *is* one of its cauldrons -- and `VialRepo`'s ingredient matched the
  bubble's first requirement in 86 of 86. Only the brew chance was its own, and
  `BubbleRepo` now carries it as `chance`.
- **A pet is one row**: `Pet` gains the world and the shipped name.
  `PetStatRepo` keeps its file, which is the one the fork imports.
- **The item trio is cross-referenced and deliberately not merged.**
  `ItemRepo`, `ItemDetailRepo` and `SpecificItemRepo` hold three different sets
  of fields about the same 2,461 items, and the last two **disagree in 408
  places** -- `displayName` on 280 rows, every one a card, and `Type` on 128. A
  merge would overrule all 408 silently, cost the fork two of the three imports
  it makes there, and move the source of 2,103 wiki pages.
- **Retiring an exported file is now declared and checked.** Repositories carry
  `exported`, and a repository that stops being written needs an entry under a
  new `[retired]` table in `export_differences.toml` naming where its rows went.
  A test fails on a retirement with no entry and on an entry for a repository
  still exported.

**How `format` was measured.** The same capture exported with the old code and
the new. **Seven files removed** -- `FeatherRepo`, `MapNameRepo`,
`MapPortalsRepo`, `MapSceneRepo`, `MonsterRepo`, `TalentEnhancementRepo`,
`VialRepo` -- **one added**, `MapRepo`, and **five surviving files changed, every
one by gaining a field and nothing else**: `TalentRepo` (`active`,
`enhancement`), `BubbleRepo` (`chance`), `PetRepo` (`displayName`, `world`),
`OrionUpgradeRepo` and `PoppyUpgradeRepo` (`bonus`). No value moved on any field
that already existed. Every one of the seven removals is declared with its
replacement.

**`renderer` is false**: nothing here touches the logic renderer.

**What was measured and left alone.** 584 pairs were examined and six merges came
out of them, which is the substance of the judgement rather than a shortfall.
`AssetRepo` shares a name with 28 other repositories and none of those is a
merge: a picture is named after the thing it depicts, which is a reference.
`SteamAchievementRepo` inside `AchievementRepo` and `AccountWideQuestRepo` inside
`QuestNameRepo` are subsets, so they are cross-references. And 11 of the 12
sections read by more than one repository are read by repositories with **not one
key in common**, which is the measurement of how weak shared input is as a
signal.
