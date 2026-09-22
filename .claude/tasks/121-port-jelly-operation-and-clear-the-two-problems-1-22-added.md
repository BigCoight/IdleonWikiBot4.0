# Task 121 — Port Jelly Operation, and clear the two problems 1.22 added

**Model:** Opus · **Size:** L · **Touches:** `repos/world7/`, `overrides/names/section_indexes/Research.toml`, `overrides/tables/readouts.toml`, `overrides/names/gem_shop.toml`

## What and why

Build 25394689 ships **Jelly Operation**, a cell-battler saved under
`save.Research`. Its maths arrived deciphered -- `JellyOperation` is **40 rules**
the corpus took whole, with no help -- but **nothing reads its table**. The
patch also added **two export problems**, 56 -> 58 on identical code, and both
are declarations that went stale rather than code that broke.

## What to build

### 1. `JellyUpgradeRepo`, reading `JellyUPG`

**40 rows, 6 columns.** The columns are settled by the rules, not guessed:

| col | meaning | from |
| --- | --- | --- |
| 0 | name, e.g. `Amoeba_Cell_Cultivation` | -- |
| 1 | level cap | -- |
| 2 | cost growth base | `pow(JellyUPG[e][2], save.Research[17][e])` in `UpgCost` |
| 3 | bonus per level | `UpgradeQTY = JellyUPG[t][3] * save.Research[17][t]` |
| 4 | base cost, 0 meaning 1 | `UpgCost` sets `JellzUpgCostDN` from it |
| 5 | description | -- |

`sushi_station_upgrade_repo.py` reads `SushiUPG` in this exact shape; follow it.
Underscores are the game's spaces.

### 2. Name `Research[44]` through `Research[51]`

`Research` went **44 -> 52 entries** and every new index is Jelly's.
**`Research[44]` is proved**: `UpgCost` reads
`floor(CustomLists.Research[44][floor(t)])` as the upgrade slot's index into
`JellyUPG`. The other seven are found the same way -- from a rule that indexes
them -- and **a trap**: `save.Research[N]` is the save, `CustomLists.Research[N]`
the table, and they are different things under one word. Anything no rule reaches
goes to the developer list with its section, not into a guessed name.

### 3. `readouts.toml`: `ResGridSquares` covers **19**, and 21 rows carry `}`

`ResGridSquares` is still **240 rows** -- nothing was lost. Two rows newly carry
the grid bonus's running total and the declaration did not follow. Re-take the
count, confirm both new rows read correctly, and say what they are.

### 4. `GemShopRepo`: duplicate key `INSTA OPERATION`

The gem shop went **6 added, 7 removed, 1 changed**. Two rows now share that
name. Settle which is which as the other gem-shop duplicates were settled.

## Already decided

Decision 22 -- an admitted gap beats an invented name. Decision 24 -- a size
coincidence is not evidence. The unknowns rule: an index no rule reaches is
asked, named with its section.

## Acceptance

- **`JellyUpgradeRepo` exports 40 rows**, registered, and the wiki page written.
- **`export --version 1.22` reports 56 problems or fewer**, with both new ones
  gone and no problem traded for a silence.
- **`export --version 1.21` still reports 56**, unchanged by this work.
- **`pytest` 3,549 or more** -- the repo brings its own test -- and no test
  weakened to pass.
- **Every unnamed `Research` index is on the developer list**, or named with the
  rule that proves it.

## If you need more

`generated/exported/1.22/logic/JellyOperation.md` is the whole system's maths.
`generated/exported/1.22/changelog.md` is the patch. `context/game/systems.md`
says what each system is and is not -- read it before deciding where Jelly sits.
