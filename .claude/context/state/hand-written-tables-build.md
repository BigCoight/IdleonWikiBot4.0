# Hand-written tables: what Task 10 built, measured

Measured 2026-09-30 on build 1.22, after merging `main` at `4f8a8ace`. The row
by row status for W16 is in [`hand-written-tables-plan.md`](hand-written-tables-plan.md).

## Rules run from the game's code

A derived table's rule is stored as the expression the game returns
(`core/extract/rule_expressions.py`, `table_rules.py`, `tier_chains.py`) and run
by `core/logic/run_rule.py` with its step and every other term bound by a
minifier-proof name (`Dream[11]`, `Companions(162)`, `server.DivCostAfter3`,
`engine.getTotalBoxesOpened()`). A term nobody binds is refused.

| Measure | Value |
| --- | ---: |
| Facts in the pass | 72: 42 before, 28 added, and main's 2 since |
| Facts pass on 1.22, all 72 | 199.7 s |
| Rule facts (formula tables) | 16 rule facts, 2 chains |
| Code-fact facts (part 2) | 10 |
| New repositories | 35 |
| Repositories changed | `BreedingInfiniteTerritoryRepo` (`hp_by_cycle`) |

`read_facts` finds the bundle's definitions once per pass; before, each fact
scoped to a block walked them again, 4.5 s each.

## The event shop history

`archive event-shop` wrote `event_shop.json` into all 53 captures (53 written,
0 failed). To 1.22 the history is 8 editions, 88 sales, all 56 upgrades:

| First build | Server key | Game's name | Upgrades |
| --- | --- | --- | ---: |
| 1.00 | `SummerFRlessgo` | -- | 8 |
| 1.00e | `WeeklyDealz` | -- | 8 |
| 1.04 | `SummerSummer` | -- | 12 |
| 1.06 | `LovelyDovey` | -- | 12 |
| 1.09 | `NowayyyYes` | Pots o Gold | 12 |
| 1.13 | `EventioG` | Birthday Ticket | 12 |
| 1.19 | `SummerFunner` | Buried Treasure | 12 |
| 1.20c | `CropFun` | Singed Cards | 12 |

`archive/index.json` is capture order, not build order: the recovered builds
were captured newest first. Editions are ordered by `Archive.in_build_order()`.

## Where the game and the wiki differ

Each is the game's value in the repository; the wiki's is for W16 to replace.

| Table | Wiki | Game |
| --- | --- | --- |
| Pet Arena wave 1 HP | 225 (the shipped columns' sum) | 273 |
| Shimmer challenge, score for the most | 16x the threshold | just over 15.21x (`ceil(10*min(4, sqrt(s/t)))`) |
| Divinity row 0, 50% and 100% | 50, 100 | 49, 97 |
| Arcade Standard Cost, reduced | 19,475 | 19,472 |
| Arcane crystal 2.000x | 172,375,471 kills | 172,380,090 (`getLOG` divides by 2.30259) |
| Elemental Sorcerer, 20 points | level 1,399,719 | never: the bonus is floored |
| Frog part drop chances | each row one row down | 40, 31, 28, 22, 19, 16, 12.5, 17 |
| Snail ranks | 51 | 56 |
| Ship frames | 6 | 7, the last behind grid square 105 |
| Obol loss chance, tier 2 up | -- | 0: `randomInt`'s floor is past 1 |
