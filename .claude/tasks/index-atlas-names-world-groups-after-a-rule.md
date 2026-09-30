# Index atlas names world groups after a rule

## Measured (2026-09-29, build 1.22)

`python -m idleonwikibot.core.tools.reports.index_atlas --version 1.22` merged
five new entries into `overrides/names/section_indexes/`. Three are wrong:

| Entry | Name written | What it is |
| --- | --- | --- |
| `TaskShopDesc[0]` | `MonsterRespawnTimeReset` | World 1's merit shop; the rule reads its row 1 |
| `TaskShopDesc[2]` | `maxBookLv` | World 3's merit shop; the rule reads one of its rows |
| `DeathNoteMobs[3]` | `MonsterRespawnTimeReset` | World 4's Death Note monsters |

The atlas names an outer index after the rule reading inside it. For a section
whose outer index is a world (`TaskShopDesc[w][row]`, `DeathNoteMobs[w]`), the
name then lands on the whole world, and the rendered logic prints
`TaskShopDesc[2 = maxBookLv][1][11]`. The two correct ones kept on Task 9's
branch are `NinjaInfo[38] = VotingBonusz` and `RiftStuff[2] = WormholeMob`; the
three above were reverted there by path, and every regeneration writes them
again because the writer merges.

## What to build

Refuse a rule name for an outer index the section's shape says is a group
(rows of rows, one per world or shop), or name it only from a rule that reads
the whole group. Re-run on 1.22 and confirm the three are not written.

## Touches

`core/tools/reports/index_atlas.py`, its test.
