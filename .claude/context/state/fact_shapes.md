# Fact shapes: measurements

Measured 2026-10-06 to 2026-10-07 on the 53 archived builds (1.00 to 1.22),
main at `ef7ab46d`.

## Fragility baseline (the readers before this work)

Every declared fact run on every archived bundle: 184 facts × 53 builds, 9,752
reads.

| | reads |
|---|---:|
| read | 7,723 |
| refused | 2,029 |
| refused before the fact's first read (system absent, or a reader written for later code) | 1,945 |
| **refused after the fact had read on an earlier build** | **84**, in 12 facts |
| crashed (an exception other than a refusal) | 0 |

| Fact | first read | refused after reading | broke between |
|---|---|---:|---|
| `orion_fills` | 1.02 | 35 | 1.03c→1.04 |
| `crop_rules` | 1.01 | 11 | 1.01a→1.02, 1.19b→1.20 |
| `boss_rules` | 1.01 | 9 | 1.01a→1.02 |
| `jar_collectible_pages` | 1.00 | 9 | 1.01a→1.02 |
| `anvil_recipe_unlocks` | 1.17 | 8 | 1.18c→1.19 |
| `armory_fills` | 1.20 | 2 | 1.20b→1.20c |
| `bubba_fills` | 1.20 | 2 | 1.20b→1.20c |
| `research_grid_fills` | 1.20 | 2 | 1.20b→1.20c |
| `summoning_discounts` | 1.20 | 2 | 1.20b→1.20c |
| `zenith_market_cost` | 1.03 | 2 | 1.04a→1.04b |
| `weekly_shop_picks` | 1.06 | 1 | 1.07→1.08 |
| `windwalker_rules` | 1.06 | 1 | 1.07→1.08 |

Values changed between consecutive reading builds 517 times, in 73 facts.

## Shapes

| Class | Facts | Declared as |
|---|---:|---|
| runnable rule | 48 | `rules_fact` (already a declaration) |
| pieces, migrated | 31 | `Pieces` |
| threshold chain, migrated | 2 | `Chain` (`anvil_point_costs`, `sailing_chest_tiers`) |
| screen fill | 12 | own family; regex readers (brief `screen-fill-readers-read-the-canonical-tree.md`) |
| pushed list | 8 | own family (`pushed`, `code_literals.pushed_lists`) |
| roll | 5 | own family (`core.extract.rolls`) |
| custom: a structure built by walking code | 44 | hand reader |
| custom: a rule with its function or a list beside it | 20 | hand reader |
| custom: per-branch formulas | 14 | hand reader |

**106 of 184 facts fit a shape**; of the 136 hand readers, 33 were migrated and
25 belong to a family. The migrated facts:

`alchemy_rules`, `anvil_point_costs`, `basic_cog_roll`, `beanstalk_bonus`,
`bravery_overflow_name`, `clamworks_class_exp`, `clamworks_names`,
`cooking_spices`, `dungeon_passive_caps`, `gaming_layout`, `guild_bonus_screen`,
`jar_collectible_pages`, `jelly_rules`, `jelly_screen`, `jewel_cog_roll`,
`jewel_rules`, `justice_endings`, `lamp_wish_costs`, `language_fonts`,
`minehead_rules`, `palette_rules`, `pet_arena_rules`, `posty_notes`,
`ribbon_rules`, `sailing_chest_tiers`, `seashell_pictures`,
`sneaking_charm_rule`, `sticker_depot`, `tesseract_rules`, `tiny_cog_roll`,
`weekly_trophies`, `windwalker_rules`, `zenith_market_cost`.

Custom by reason (from the declarations): `arcade_ball` reads values by
looking up pushed constants by index; `enemy_rules` joins five unrelated rules
whose lists are built through closures; `tiny_cog_bonus` joins a runnable rule
with a list; `weekly_shop_picks` maps picks by counting pushes.

## Migration: each migrated fact against its old reader, all 53 builds

Compared as parsed, per build; key order checked on 1.22 and 1.00 by the facts
pass below.

| Fact | identical | gained (old refused) | both refuse | differ / lost |
|---|---:|---:|---:|---:|
| 19 facts | 53 each | 0 | 0 | 0 |
| `jewel_rules` | 35 | 18 | 0 | 0 |
| `zenith_market_cost` | 41 | 5 | 7 | 0 |
| `jar_collectible_pages` | 44 | 9 | 0 | 0 |
| `palette_rules` | 7 | 46 | 0 | 0 |
| `gaming_layout` | 7 | 46 | 0 | 0 |
| `sneaking_charm_rule` | 7 | 46 | 0 | 0 |
| `windwalker_rules` | 32 | 21 | 0 | 0 |
| `posty_notes`, `minehead_rules` | 35 | 0 | 18 | 0 |
| `sticker_depot` | 33 | 0 | 20 | 0 |
| `tiny_cog_roll`, `ribbon_rules`, `jelly_rules`, `jelly_screen` | 1 | 0 | 52 | 0 |

Every gained build reads the value the later builds read (one value across all
53 for `palette_rules`, `gaming_layout`, `sneaking_charm_rule`,
`windwalker_rules`, `jar_collectible_pages`; `jewel_rules` node 8, exempt 19;
`zenith_market_cost` columns 1 and 2, below 1e6). Three of the twelve facts that
broke are among them: 12 of the 84 refusals after a first read are gone.

## `_customblocks.json`, old pass against new

| Build | result |
|---|---|
| 1.22 | byte-identical (3,205,736 bytes, 184 records) |
| 1.00 | every record the old pass wrote is written identically; 5 records added: `gaming_layout`, `jewel_rules`, `palette_rules`, `sneaking_charm_rule`, `windwalker_rules` (2,754,820 → 2,756,050 bytes) |

## `companion_legacy_odds`

The four `walk(body)` calls over the bundle are gone; the pushes and the
multipliers are found by their bytes and confirmed by the syntax tree.

| Build | before | after | record |
|---|---:|---:|---|
| 1.22 | 18.15 s | 0.02 s | equal as parsed |
| 1.00 | 16.66 s | 0.02 s | equal as parsed |

## The capture view, on 1.22

- `RunCodeOfType.Costs2TypeAnvilPA`, the whole branch clicked: the chain offer
  reads `anvil_point_costs`' record byte for byte; the saved declaration
  (`Chain()` on the branch) reads it again (`tests/test_capture_view.py`).
- `Design_23_23_EveryScene._event_Every1sec`, three pieces clicked: the offer
  reads `startCap 2, gridBonus 69, jellyBonus 29, climbs 9, climbChance 0.5,
  lastKind 2, tierCap 9`, the declared fact's values (its `kinds` is `lastKind
  + 1`); the saved declaration reads 1.22 the same.
- The Birthday gift chain (`"Gift"==this._Ani`), opened by
  `/capture?find=ResetFrag`: its rarest strings each sit in two or more chains,
  so the offer anchors on the surrounding function's rarest string and holds
  the chain by an arm's value; it reads the nine bands of Task 20's brief
  (ResetFrag below 4, Timecandy1 below 10, ... PremiumGem). No fact is saved
  for it.
- A handler page's first open costs 18-21 s (parse and the handler list, once
  per build); an offer after that 0.2 s.

## Robustness checks (`tests/test_fact_shapes.py`)

- `tiny_cog_roll` on a rebuilt snippet with the receivers renamed, the sum's
  terms swapped and the loop test written `d<9`: the same record.
- The same with `JellyOperation("RoG_BonusQTY",29,0)` removed: refused, naming
  `jellyBonus` alone and the nearest candidate,
  `floor(min(2, ResearchStuff("Grid_Bonus", 69, 0) / 100 + random.randomFloat()))`,
  71% alike.

## The facts pass, old code against new

One process each, run one after the other on the same machine, after the
anchor scope rule (an anchor's scope is the innermost function holding it; a
method name's, its own function; never a function over 2 MB).

| | old | new |
|---|---:|---:|
| 1.22, whole pass (184 facts) | 271 s | 256 s |
| 1.22, the 34 rewritten facts together | 36.1 s | 16.1 s |
| 1.22, `_customblocks.json` | | byte-identical |
| 1.00, `_customblocks.json` | | as in the table above |

Before the scope rule the new pass took 365 s on 1.22: four anchors
(`_UIinventory13`, `_UIinventory14`, `_DummyList3`, `JewelDesc`) occur outside
every function, so their scope was the bundle's wrapper and its whole canonical
tree was built (`gaming_layout` alone 74 s). The migration table above was
re-measured after the rule: unchanged.

## Exported data, old code against new (1.00)

`export --version 1.00 --no-typescript` on the same re-extracted sections, the
old pass's `_customblocks.json` against the new pass's.

| | |
|---|---|
| files written by both (673) | keys identical; 667 byte-identical, the other six are the two repositories below (repo and list each), `problems.json` and `find.sqlite` |
| values changed | `GamingPaletteRepo` 17 and `SneakingItemRepo` 8 `bonusCurve` values: the rule the later builds read |
| files only in the new export (12) | `GamingPalettePlaceRepo`, `GamingPaletteRuleFacts`, `GamingSuperbitPlaceRepo`, `JewelRulesFacts`, `SneakingRulesFacts`, `WindwalkerRulesFacts` (repo and list each); the same repositories' keys as on later builds |
| `problems.json` | five repositories' problems gone |
| `update_report.json` (written by `update`, not `export`) | gains `changed_facts`; a report without it loads with an empty list |

No key of any exported repository changed.

## Costs

- One fact over all 53 builds with `facts-history`: 84 s with 8 workers (the
  parse dominates). The full baseline (184 facts × 53 builds): about 35 min with
  8 workers, about 280 s a build.
- A shape reads in 0.02 to 0.3 s on 1.22: its anchor is found by its bytes, and
  only the functions holding it are built into canonical trees (Tiny Cog: a
  54,924-byte function, 5,578 nodes, 0.12 s).
