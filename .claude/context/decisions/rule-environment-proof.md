# Rule environment: the proof

Build 1.24 (facts regenerated from `task-W114` into the worktree's own copy of the 1.24 sections). Before is `task-W113`, after is `task-W114` at `9c4a481c1`.

## Values

| Rule | Rows | Equal to W113's bindings | Equal to the live page (1.23) | Not compared |
| --- | --- | --- | --- | --- |
| `Cost_FountainUPG` (formula) | 60 | 60 | live has no Fountain table | |
| `Cglunko_upgCost` (formula) | 24 | 24 | 23 of 23 | 1 row new in 1.24 |
| `MeasurementCost` (formula) | 17 | 17 | 17 of 17 | |
| `GambitBonuses` (formula in `gambitPoints`) | 19 | the live formula is W113's method | 19 of 19 | |
| `WellOpal_cost` (18 steps, rounded) | 18 | | 18 of 18 | |
| `VillagerExpREQ` (199 levels, rounded) | 8 villagers | | villagers 0-4: 199 of 199 each | villagers 5-7 are new in 1.24 |

Not a single binding is passed except the page's input: `L`, `gambitPoints`, or the named save slot a step sets. A priced row names its rule and arguments only; the formula writer runs it.

## Before and after

### Fountain (`Cost_FountainUPG`)

Before, `fountain_resource_repo.py` (40 lines) and its model (20): the caller rebuilt `CustomLists.h.HoleFountUPG` from the repository's rows and fed it back:

```python
lists = {"h": {"HoleFountUPG": {one.group: {one.index: {BASE_COST: one.base_cost, COST_SCALING: one.cost_multiplier}}}}}
cost=Priced(fact=..., rule="Cost_FountainUPG", arguments=[one.group, one.index],
            level=FOUNTAIN_LEVEL, bindings={"CustomLists": lists})
```

After, `fountain_price_repo.py` (17 lines), no model of its own:

```python
priced = Priced(CAVERNS_SHOP_COSTS, "Cost_FountainUPG", over=FountainUpgradeRepo)
```

### Cove (`Cglunko_upgCost`)

Before, `cove_shape_repo.py` (54) and its model (28): three discounts typed at 0, `RandoListo2[14]` rebuilt, the level term typed:

```python
NO_COVE_DISCOUNTS = {'Holes2("Cglunko_upgBon",7,0)': 0, 'Holes("StudyBolaiaBonuses",17,0)': 0, "OptionsListAccount[604]": 0}
lists = {"h": {"RandoListo2": {14: {one.index: one.cost_base}}}}
```

After, `cove_price_repo.py` (15): `priced = Priced(CAVERNS_SHOP_COSTS, "Cglunko_upgCost", over=CoveUpgradeRepo)`. The two discounts are calls the runner runs at a fresh account; the level term is declared once in the fact (`page_inputs`).

### Measurements (`MeasurementCost`)

Before, `measurement_price_repo.py` (32), `measurement_rules_facts.py` (32) and a model (17): the Fountain's cut typed at 0. After, `measurement_price_repo.py` (17): one `Priced`. `Fountain_BonTOT` and `Fountain_MarbleBon` run from the fact.

### Gambit (`GambitBonuses`)

Before, `gambit_need_repo.py` (49) and its model (24): the tutorial flag, `GambitPtsREQ`'s answer and both `HolesInfo[71]` fields typed per row, and `Log2`/`getLOG` handed over as helpers. After, `gambit_points_repo.py` (17): `Priced(GAMBIT_RULES, "GambitBonuses", over=GambitBonusRepo, input="gambitPoints")`. `Log2` and `getLOG` are written out from the fact's stored branches.

### The well and the villagers (`WellOpal_cost`, `VillagerExpREQ`)

Before, `cavern_steps.py` (53, shared by eight rules) with `ONE_TIME_UPDATES = pending(389.1)` and `answered("Holes", {"VillagerLV": level})`, `camp_lists.py` (39), and `rule_steps.py` (64). After:

```python
stepped = Stepped(CAVERN_RULES, "WellOpal_cost", shown="round")
stepped = Stepped(VILLAGER_RULES, "VillagerExpREQ", over=VillagerRepo, args=("index",), shown="round")
```

The repository holds no bound of the bot's. How far a page lists the steps is the subject's, beside it as a `bot_parameter`, through `Sampled` (`core/wiki/sampled.py`): `Sampled((WellOpalCostRepo,), OPALS, offset=1)`, `Sampled((VillagerExpRepo,), LEVELS)`. The proof ran them over 1 to 18 and 1 to 199, the live page's ranges.

`VillagerLV` runs from the fact and reads the named slot. `DoOnceREAL` is read from the game (`one_time_updates`: 398.1 on 1.24, 395.1 on 1.23). W113's typed 389.1 is a step behind the newest update.

## What the declaration no longer says

The fact says what each argument picks and which save slots a rule reads by number:

| Rule | Its arguments pick | Save slot a step sets | Still declared |
| --- | --- | --- | --- |
| `Cost_FountainUPG` | `HoleFountUPG[t][i]`: the row key `group:index` | | `over=` |
| `Cglunko_upgCost` | `RandoListo2[14][t]` | | `over=` |
| `GambitBonuses` | `HolesInfo[71][t]` | | `over=` |
| `MeasurementCost` | no section (its `t` reads only the save) | | `over=`, `args=("index",)` |
| `WellOpal_cost` | | `Holes[11][9]` | |
| `VillagerExpREQ` | no section | `Holes[1]`, through `VillagerLV` | `over=`, `args=("index",)` |

`over=` stays declared: which repository's rows a rule runs on is not in the code, and 20 repositories read `HolesInfo`. The kind checks it against the fact: a source that does not read the section the arguments pick is refused, naming both. A rule reading several save slots by number names its step's slot by its save name (`slot=`).

## Line counts

| | Before (W113) | After (W114) |
| --- | --- | --- |
| The six repositories and their models | 388 (11 files) | 117 (7 files) |
| The library they stand on | `rule_steps.py` 64, `priced.py` 28, bindings in each repository | `rule_environment.py` 335, `rule_reads.py` 381, `declared.py` 243, `sampled.py` 70, `rule_pricing.py` 98, `rule_runs.py` 61, `rule_price.py` 37, `one_time_updates.py` 46 |

## What the machinery is

- **The rule fact declares its reads.** Each branch lists its terms by kind: argument, data section, game attribute, engine state, call, or unknown; the section row each argument picks; the save slots it reads by number; and the terms a page sets (`page_inputs`). A declared input the rule no longer reads refuses the fact.
- **The branches rules call are stored once per build** (`facts/rule_calls.py`), following `_customBlock_Holes`'s hand-over to `Holes2`.
- **One runner** (`core/logic/rule_environment.py`) answers each kind from the build:
  - sections, as the game ships them;
  - save slots from the fresh-account profile: 0, the value after a load's one-time updates, the first scene past the tutorial;
  - calls, by running the stored branch;
  - a scratch map per run;
  - `for` loops and `i++`.

  An unknown term is refused by name.
- **Declared kinds** (`repos/_core/declared.py`): `Priced` and `Stepped`. Their `build()` is written once; a declared repository is its declaration alone.

## Measured costs

- Facts: the branches rules call are stored once per build, in `rule_calls` (244 branches, 353 KB); the 74 rules facts hold only their own branches (130 KB). `_customblocks.json` for 1.24 goes from 3.4 MB to 3.85 MB (5.6 MB with a copy per fact). The 1.24 facts run took 83 s; `rule_calls` reads every dispatch of the bundle once (24 s).
- Six facts that refused before now read: the branch that refused them is `InitItemDefinitions`, a function that returns nothing. It is listed under `rule_calls`' `unanswered` (90 calls), and a run is refused only where it reaches one.
- The called branches hold unknown-term reads (minifier locals such as `nb`, `hb`); each is refused by name only where a run reaches it.

## Not yet done (items 3-6 of the brief)

- the W113 subject declarations and typed curves;
- `Join`, `per_level` and the declared Combined;
- the subject-shape check and the hand-`build()` check, with their counts on `task-W113`;
- the `new-repo` and `new-subject` scaffolds;
- the `check` command and the subject compare, with their timings.
