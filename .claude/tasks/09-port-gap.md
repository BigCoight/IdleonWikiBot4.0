# Task 09 — Close the port gap from 3.0

**Status: triage and tracker done 2026-08-25; porting not started.** Independent
of every other task on the board.

The maintainer, 2026-08-25: *"I think we don't have the full items repo/specific items repo
from 3.0 yet, among others."*

Correct, and the gap is roughly twice what the tracker said and half again what
the first pass at this brief said.

## The finding

**Corrected 2026-08-25 during the triage.** The first version of this brief
measured against `Desktop/IdleonWork/IdleonWikiBot3.0` and reported 120 source
repositories and a gap of 78. That is the wrong tree. There are two on disk, and
the one `docs/still-to-port.md` was generated from is the other one.

| Tree | Repos | Era |
| --- | ---: | --- |
| `Desktop/IdleonWork/IdleonWikiBot3.0` — the maintainer's own | 120 | 2.28, no World 6/7 |
| `IdleonWork/IdleonWikiBot3.0-master` — the fork | 165 | current |

The fork is a **strict superset**: `set(own) - set(fork)` is empty. Decision 53
makes it the port source and the denominator. Measured against it:

| | Count |
| --- | ---: |
| Fork repositories | 165 |
| 4.0 repository classes | 61, in 59 files |
| **Fork repos with no same-named 4.0 class** | **111** |
| 4.0 classes with no fork counterpart | 7 |

Two claims in the first version of this brief were also wrong and are corrected
here. Its "26 entries name repositories that exist in neither tree — proposed new
World 5–7 tables" is false: **all 39 tracker entries exist in the fork**, and the
generator cannot emit a name that is not a file in its source. And of its two
"plausible and unverified" renames, `EnemyRepo` → `MonsterRepo` and
`PostOfficeRepo` → `PostOfficeUpgradeRepo`, **both are wrong** — `EnemyRepo` is a
nine-dependency aggregator, and `PostOfficeUpgradesRepo` already exists under that
name in the fork. That is exactly the failure the brief warned about, committed by
the brief.

### Why the tracker missed them

`docs/still-to-port.md` recorded **what the auto-generator tried and could not
prove**, not what is missing. Measured by instrumenting `survey`: of 165 fork
repositories it recorded 38 and dropped **127 before any record**.

| Dropped silently because | Count |
| --- | ---: |
| Already ported (matched on model-module stem) | 51 |
| Depends on one or more other repositories | 34 |
| Reads two or more sections | 12 |
| Section is not a flat list of string rows | 17 |
| Declares no section | 6 |
| Section alias not in the fork's `CodeReader`, or not extracted in 1.19 | 4 |
| Reaches the recorded checks | 38 |

It was also stale in the other direction: three of its 38 entries
(`PostOfficeUpgradesRepo`, `InfiniteTerritoryRepo`, `PoppyUpgradeRepo`) had
already been ported. The already-ported test matched *model module stems*, and
those three live in files that hold two repository classes each — which also
breaks `coding_style.md`'s one-repository-per-file rule and is worth fixing on its
own.

That is the real defect. A tracker that cannot see the difference between "tried
and failed" and "never attempted" reports a project as nearly finished when it is
a third ported.

## What was built

1. **`overrides/port_map.toml`** — the triage. Every fork repository that is not
   simply ported under its own name is recorded here as a rename or a deliberate
   drop, with `evidence` and `reason`, following `overrides/asset_families.toml`'s
   standard.
2. **`tools/port.py`** — restructured. `survey` records a verdict for **every**
   candidate rather than dropping most of them through unrecorded `continue`s.
3. **`tools/port_coverage.py`** — replaces `tools/hand_port_report.py`, whose name
   described the old, smaller question. Renders `docs/still-to-port.md` as a
   coverage report and **raises** on an unverifiable claim in the map.
4. **`docs/still-to-port.md`** — regenerated. Headline is coverage.

Renames are machine-verified, not asserted: the target 4.0 repository must exist
and must read at least one section the fork repository read. Verified:

| Fork | 4.0 | Shared section |
| --- | --- | --- |
| `DungItemRepo` | `DungeonItemRepo` | `DungItems` |
| `DungEnhanceRepo` | `DungeonEnhancementRepo` | `DungEnhanceINFO` |
| `EnemyDetailsRepo` | `MonsterRepo` | `scripts.MonsterDefinitions` |
| `TalentNameRepo` | `TalentRepo` | `TalentIconNames` |

## Porting — not started

Decisions 56, 57 and 58 settle the shape before any of it is written.

- **The aggregators are real repositories.** `ItemRepo`, `EnemyRepo` and
  `SourceRepo` become repositories with an empty `sections` tuple and annotated
  dependency attributes. `SourceRepo` has **16** dependencies and 347 lines, so
  all three are late work. `ItemRepo` builds without `notes` and without the wiki
  `itemSet`; both come from repositories decision 3 drops, and the absence is
  recorded rather than filled.
- **`SpecificItemRepo` keeps its 20 subtypes**, one model per file, a
  discriminated union on `typeGen`.
- **Neither item repository is small.** Measured: `SpecificItemRepo` has 11
  dependencies, **6 of them unported** — `CardDropChanceRepo`,
  `FishingToolkitRepo`, `RecipeRepo`, `StampDescriptionRepo`, `StorageOrderRepo`,
  `TrapBoxRepo`. `ItemRepo` has 10, **all 10 unported**, two of which
  (`ItemNoteRepo`, `WikiSetRepo`) are decision 3 drops it must build without. So
  the batch the maintainer asked for is really 16 repositories plus 20 item models, and the
  six leaves come first.
- **Order**: the item repositories, then the enemy group —
  `DropTableRepo`, `EnemyTableRepo`, `SubTableRepo`, `BossDetailRepo`,
  `EnemyNavRepo`, `MapDataRepo`, `DungEnemyRepo`, `DetDropsRepo`, plus
  `MapNameRepo` and `MapPortalsRepo`. The NPC group waits.

Follow `docs/adding-a-data-type.md` and the existing repositories.

**Do not widen a model's fields to make a row fit.** Do not guess a column
mapping. A repository that cannot be built honestly stays on the tracker with what
is missing, which is the whole reason the tracker exists.

## Open questions

Answered on 2026-08-25 and recorded as decisions 53 and 56–58: the port source,
the aggregators, the item model shape and the next batch.

Still open, and not blocking until the NPC group is reached:

1. ~~**`NpcHeadRepo`'s random MMM / starsign assignment.**~~ **Answered
   2026-08-25, decision 72: lift the 95 rolled values from the 3.0 tree's
   exported `NpcHeadRepo.json` into `overrides/`, and roll fresh, name-seeded
   values only for NPCs added later.** Keeps every value the wiki already shows.
   The original question, for context:

   **`NpcHeadRepo`'s random MMM / starsign assignment.** Decision 4 says "seeded
   from the NPC's name so it is stable". 3.0 does not do that: `doMMM` and
   `doStarsign` call `random.choice` on an unseeded global, once, and only for
   NPCs with no wiki page — every other NPC's values come off the wiki template.
   They were rolled once and are not reproducible from the code.

   They are not lost, though: `IdleonWikiBot3.0/exported/repo/Npc/NpcHeadRepo.json`
   still holds them — 95 NPCs, 94 with a maiden name and star sign, 95 with a
   birth weight. So the choice is (a) lift that table into `overrides/` and keep
   the exact joke the wiki already shows, or (b) seed a fresh stable assignment
   from the NPC's name, which changes every published value.

2. **Where should the fork live?** It is in `Downloads/`, and it is now the port
   source and the denominator of the coverage number. If it is cleared,
   `tools/port_coverage` cannot run.

## Acceptance

Triage and tracker, **met**:

- Every one of the 165 fork repositories is in exactly one bucket with a reason,
  and renames are evidenced by a shared section, checked on every run.
- `docs/still-to-port.md` reports coverage and its headline number is defensible.
- Tests, ruff, mypy clean.

Porting, **outstanding**:

- `ItemRepo` and `SpecificItemRepo` build, with rows and no validation failures.
- The full pipeline still runs; row and problem counts reported before and after.
