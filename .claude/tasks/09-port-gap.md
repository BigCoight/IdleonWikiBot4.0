# Task 09 — Close the port gap from 3.0

**Status: triage and tracker done 2026-08-25; the item batch and the enemy group
done 2026-08-26. Coverage 75 of 160 — 47%.** Independent of every other task on
the board.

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
| `Desktop/IdleonWork/IdleonWikiBot3.0-master` — the fork | 165 | current |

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

## Porting — the item batch, done 2026-08-26

Decisions 56, 57, 58 and 78–84 settle the shape; the batch that landed is the
six leaves plus `SpecificItemRepo`.

**Ported.** `CardDropChanceRepo`, `FishingToolkitRepo`, `RecipeRepo`,
`StampDescriptionRepo`, `StorageOrderRepo`, `TrapBoxRepo`, then
`SpecificItemRepo` with 20 item models under `models/item/specific/` — a
discriminated union on `typeGen`, as decision 57 asked, with the TypeScript
emitter taught to express one (decision 80).

Verified against 3.0 row by row. Three leaves are byte-identical;
`SpecificItemRepo` covers all 2,400 of 3.0's keys and adds 39. Every remaining
difference is a 3.0 defect or a recorded decision — the table is in
`state/findings.md`, and the largest is 744 rows where 3.0 published
`miscUp2: "00"` for items with no second bonus.

**`ItemRepo` is deferred, and the brief's "ten dependencies" was wrong.**
Through the closure it is about **30 repositories**: `SourceRepo` brings 16 of
its own, and `DetDropsRepo` brings `DropTableRepo`, `EnemyTableRepo` and
`SubTableRepo`, which pull in the whole enemy group. Decision 78 states it.
So the next batch is decision 58's enemy group, which is what unblocks it.

Four bugs in already-ported 4.0 code were found by republishing values these
repositories produce, and fixed: `Monster.name` was title-cased and damaged 34
of 398 names; statue effects lost their capital to their `@` marker on all 32;
`repos/overrides.py` is not repository code and now has a single import seam;
and a subclass of a positional model inherits no `column()` bindings (recorded,
not fixed — nothing relies on it).

Follow `docs/adding-a-data-type.md` and the existing repositories.

**Do not widen a model's fields to make a row fit.** Do not guess a column
mapping. A repository that cannot be built honestly stays on the tracker with
what is missing, which is the whole reason the tracker exists.

## Porting — the enemy group, done 2026-08-26

Decision 58's ten: `DropTableRepo`, `EnemyTableRepo`, `SubTableRepo`,
`BossDetailRepo`, `EnemyNavRepo`, `MapDataRepo`, `DungEnemyRepo` (ported as
`DungeonEnemyRepo`, a fifth evidenced rename), `DetDropsRepo`, `MapNameRepo`,
`MapPortalsRepo`. Decisions 111–114 settle the drop model, the engine's runtime
inserts, the boss attack names and the map keying.

Verified against 3.0's own 1.19-era export, row by row. **Four are identical**
— `DropTableRepo` (49 keys), `SubTableRepo` (44), `DungeonEnemyRepo` (49),
`MapPortalsRepo` (327). Every difference in the other six is a placeholder key,
a recorded decision, or a 3.0 defect; the table is in `state/port.md`.

Three defects found and fixed, each measured before being believed:

- **The engine splices 26 drops in after load**, none of them in any section.
  3.0 carried 22 and put four on the wrong monster. They are now in
  `overrides/drop_inserts.toml`, each citing the byte offset in the bundle
  where the engine does it. Reproducing 3.0's obol chances exactly is what
  confirms the table.
- **19 of 122 boss attack damage values were being discarded** by 3.0's
  name-keyed attacks colliding on the word `filler`.
- **Six monsters linked to `Blank`**, a monster that does not exist, because
  3.0 asked for the card after the last one in a set.

**`ItemRepo` is 14 repositories away, from 19** — measured through its whole
38-repository closure. The NPC group is what stands in the way now, which is
what decision 58 said it would be. That is the next batch.

## Open questions

All answered. Decisions 53 and 56–58 settled the port source, the aggregators,
the item model shape and the next batch. Decisions 78–84, on 2026-08-26, settled
this run's scope, what to do with an unclaimed `typeGen`, the TypeScript union,
`Card` gaining `category` and `order`, 3.0's `miscUp2` bug, where the
hand-authored item tables live, and the two card-drop-chance questions.

1. ~~**`NpcHeadRepo`'s random MMM / starsign assignment.**~~ **Answered
   2026-08-25, decision 72: lift the 95 rolled values from the 3.0 tree's
   exported `NpcHeadRepo.json` into `overrides/`, and roll fresh, name-seeded
   values only for NPCs added later.** Keeps every value the wiki already shows.

2. ~~**Where should the fork live?**~~ **Answered by decision 69 and done
   2026-08-26: it is at `Desktop/IdleonWork/IdleonWikiBot3.0-master`.** The zip
   it came from is still in `Downloads/`.

Nothing is outstanding. Decisions 111–114, on 2026-08-26, settled the enemy
group's drop model, its runtime inserts, its boss attack names and its map
keying. The next run is the NPC group, plus `SourceRepo` and the seven other
repositories `ItemRepo` still waits on.

## Acceptance

Triage and tracker, **met** 2026-08-25:

- Every one of the 165 fork repositories is in exactly one bucket with a reason,
  and renames are evidenced by a shared section, checked on every run.
- `docs/still-to-port.md` reports coverage and its headline number is defensible.
- Tests, ruff, mypy clean.

The item batch, **met** 2026-08-26:

- `SpecificItemRepo` builds: 2,441 rows, 2,439 keyed, no validation failures.
  `ItemRepo` is deferred on a measurement, not skipped.
- 510 tests, `ruff` and `mypy --strict` clean over 303 files.
- The full pipeline runs. Before: 61 repositories, 24,261 rows, 23,998 keyed,
  253 files, 12 problems. After: 68 repositories, 27,471 rows, 27,204 keyed,
  307 files, 19 problems — the 7 new ones being 2 genuine duplicate recipe names
  and 5 lines counting the 41 unclaimed items.

The enemy group, **met** 2026-08-26:

- All ten build. 4 of the 10 are byte-identical to 3.0's export; every
  difference in the other 6 is explained on the row.
- 928 tests, `ruff` and `mypy --strict` clean over 359 files.
- The full pipeline runs. Before: 68 repositories, 27,471 rows, 27,204 keyed,
  307 files, 19 problems. After: 78 repositories, 29,944 rows, 29,304 keyed,
  352 files, 20 problems — the one new problem being a genuine duplicate map
  name in the game's own data.
