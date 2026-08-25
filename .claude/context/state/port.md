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

### Coverage, re-measured 2026-08-26 after the item batch

| Bucket | Count |
| --- | ---: |
| Ported under the same name | 61 |
| Renamed, evidenced by a shared section | 4 |
| Dropped (decision 3) | 5 |
| Outstanding | 95 |
| **Total in the fork** | **165** |
| New in 4.0, no source counterpart | 3 |

**65 of 160 -- 41%**, up from 58 of 160 (36%). The seven are the six item
leaves -- `CardDropChanceRepo`, `FishingToolkitRepo`, `RecipeRepo`,
`StampDescriptionRepo`, `StorageOrderRepo`, `TrapBoxRepo` -- and
`SpecificItemRepo` on top of them, with 20 item models. The three with no
counterpart are still `AssetRepo`, `GuildIconRepo` and `TitanRepo`; no fork
repository reads `Titans` or `GuildIcons`.

Outstanding, by what makes it hard:

| Group | Count |
| --- | ---: |
| Depends on other repositories | 30 |
| Indexed into a ragged section | 27 |
| Section is not a flat table | 15 |
| Reads more than one section | 11 |
| Field mapping cannot be trusted | 6 |
| Not a parsed section (hand-authored constants) | 3 |
| Section is not available in 1.19 | 2 |
| Custom parsing | 1 |

The generator can emit **none** of them: `tools/port --write` produces 0. Every
remaining repository needs a hand port.

**`ItemRepo` is about 30 repositories away, not ten.** `SourceRepo` brings 16
dependencies of its own and `DetDropsRepo` brings the whole enemy group.
Decision 78 defers it on that measurement; decision 58's enemy group is what
unblocks it.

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

Re-measured 2026-08-26, after the item batch: **68 repositories, 307 files,
27,471 rows, 27,204 keyed, 19 problems.** Before it: 61 repositories, 253 files,
24,261 rows, 23,998 keyed, 12 problems.

`AssetRepo` is 17,936 of the rows and `SpecificItemRepo` a further 2,441; the
other 66 repositories are 7,094 between them, which is where the long-quoted
"4,683 rows" has drifted from.

Of the 19 problems, 12 are the same genuine duplicate names as before. The 7 new
ones are 2 more duplicates in the game's recipe names and 5 lines counting the 41
items whose `typeGen` no model claims (decision 79). None is a bad value.

