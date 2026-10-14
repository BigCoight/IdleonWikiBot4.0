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
| screen fill | 12 | `Fills` (8), `Pieces` (4); see "Screen fills on the canonical tree" |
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

## Screen fills on the canonical tree

Measured 2026-10-07 on the 53 archived builds, main at `63946871`; each fact
read by `read_facts` on the parsed (and, before 1.00, normalised) bundle, old
code against new, compared as written JSON.

| Fact | declared as | identical | gained (old refused) | differ | both refuse |
|---|---|---:|---:|---:|---:|
| `compass_fills` | `Fills` | 53 | 0 | 0 | 0 |
| `legend_talent_fills` | `Fills` | 53 | 0 | 0 | 0 |
| `alchemy_bubble_fills` | `Fills` | 53 | 0 | 0 | 0 |
| `coral_fills` | `Fills` | 53 | 0 | 0 | 0 |
| `sushi_upgrade_fills` | `Fills` | 27 | 0 | 0 | 26 |
| `jelly_upgrade_fills` | `Fills` | 1 | 0 | 0 | 52 |
| `minehead_upgrade_fills` | `Fills` | 0 | 0 | 35 | 18 |
| `fountain_fills` | `Fills` | 0 | 7 | 14 | 32 |
| `orion_fills` | `Pieces` | 9 | 44 | 0 | 0 |
| `bubba_fills` | `Pieces` | 5 | 39 | 0 | 9 |
| `research_grid_fills` | `Pieces` | 5 | 28 | 0 | 20 |
| `armory_fills` | `Pieces` (+ `Fills.following`) | 5 | 2 | 0 | 46 |

- **Every differ is one of two values.** `minehead_upgrade_fills` row 28 writes
  the row as `28` where it wrote the screen's place expression (35 builds; the
  repository's row 28 is unchanged). `fountain_fills` adds `2:2` and `2:3` (14
  builds): the game tests `2||3||4`, which the old regex read as `4` alone; `2:4`
  is unchanged.
- **Every gained build reads the one value the later builds read**: orion from
  1.00, bubba from 1.02, research_grid from 1.06, armory 1.20c and 1.20d.
  fountain 1.14 to 1.17b read the two waters those builds have.
- **Refusals after a first read in the twelve: 41 before, 0 after.** Across
  all 184 facts, `facts-history` over the 53 builds in the task's worktree
  (4 workers, about 50 min): **31**, in `crop_rules` 11, `boss_rules` 9,
  `anvil_recipe_unlocks` 8, `summoning_discounts` 2, `weekly_shop_picks` 1;
  the baseline's 84 less the 12 the shape migration removed and these 41. Each of
  the 41 was a minifier rename: Orion's index `i` became `s` at 1.04 and `i`
  again at 1.20c; `y.replace` became `z.replace` in 1.20c and 1.20d.
- `tesseract_rules`, `jewel_rules` and `jelly_rules`, whose patterns hold `$$$`
  (whose matching gained "`x + $$$` is also `x` alone"): identical on all 53.
- 1.22's `_customblocks.json`, re-extracted with `--facts-only`: 184 records in
  the same order; `fountain_fills` and `minehead_upgrade_fills` differ as above,
  `weekly_shop_picks` in key order only (its reader iterates a `set`).
- **Export of 1.22, old code against new** (`--no-typescript`, 848 files each):
  `FountainUpgradeFillRepo` gains rows `2:2` and `2:3` with the same keys;
  `WeeklyShopPickFacts` reorders; no exported key changed. `format: false`.
- Read time on 1.22, the twelve together: 6.5 s old, 5.8 s new. The regex
  readers took 0.02 to 0.08 s each and the tree readers take 0.14 to 0.98 s,
  except `bubba_fills` (1.94 to 0.16 s) and `coral_fills` (2.55 to 0.16 s).

## Every reader generic, every capture shown

Measured 2026-10-15 on the 53 archived builds (1.00 to 1.22), the branch
before its merge of main.

### The kinds, re-counted (232 facts, traced on 1.22)

| Kind | Before | After |
|---|---:|---:|
| Shapes, spans marked | 61 | 90 |
| Runnable rules, each branch outlined as a formula run as code | 49 | 49 |
| Hand-written readers | 122 | 93 |

The 90 shapes: `Pieces` 56, `Join` 13, `Collect` 8, `Fills` 8, `PerBranch` 2,
`Chain` 2, `Run` 1. **Every fact on `/facts/code` shows marks or an outlined
rule**: no fact on 1.22 shows "no span is marked". A hand reader's values are
placed where a shared helper read them: `literal`, `text_of`, `branch_value`,
a shape's holes (now logged when read inside hand code), `links.read_on` on
the canonical tree, and a number whose text a helper read.

### Regex over the bundle, re-measured

| | Before (main, 2026-10-14) | After |
|---|---:|---:|
| Facts read by the tree only | 154 | 232 |
| Facts mixing in regex | 42 | 0 |
| Facts reading by regex only | 35 | 0 |
| Tree-sitter `#match?` predicates in fact readers | 40, in 18 modules | 0 |

`tests/test_no_regex_over_source.py` scans every fact module and every
`core/extract` module one imports, for `re` and for a regex query predicate.
Its allow-list: `evaluate.py` (a numeric literal's text, isolated by the tree,
told hex, octal or binary), `offer.py` and `writer.py` (a fact's own name, not
the bundle), `basic_cog_roll.py` (string literals the shape isolated, split).

Readers that named a term by a regex over its text now name it by **runs of
leaves** (`code_literals.written`, `find_written`): `Math.min(2, ...
KillroyDMG` is `("Math", ".", "min", "(", "2", ","), ("KillroyDMG",)`, found
from where its longest name is written, not by a query over the whole tree.

### Against the old readers: every fact, every build

All 232 facts read on all 53 builds with the branch, compared with the readers
before this work (`5ce8608c`), as parsed:

| Result | Facts |
|---|---:|
| identical on every build both read, refused where both refuse | 218 |
| gained builds, with the value the later builds read | 8 |
| gained builds, with a value the content of that build gives | 4 |
| differing, reading what the later builds read | 2 |
| lost a build, or refused where the old reader read | 0 |

- **Gained, with the later value**: `class_drops` +46, `coral_kid_swaps` +48,
  `crop_rules` +18, `lab_board` +18, `summoning_discounts` +48,
  `tempest_drops` +51, `weekly_shop_picks` +21, `worship_enemies` +18.
- **Gained, the build's own content**: `boss_rules` +16 (1.00 to 1.00f, and
  1.02 to 1.04c, where the old reader broke: the value equals 1.01's);
  `recipe_rules` +46 (the last meal is 70 before 1.05, 73 after);
  `scene_spawns` +16 (1.20b lacks scene 161, and scene 3's critter is Critter2
  where 1.20c reads Critter11); `tome_rules` +52 (the bonus list changes at
  1.04).
- **Differing**: `arcade_grants` on 18 builds (1.00 to 1.04c) now reads the
  draw thresholds (`below`, `chance`) of a19, a21 and a26, which the old regex
  missed: it required the minifier's receiver letter `p`, and those builds use
  another; from 1.05 both read the same. `npc_appearance` on 12 early builds
  adds the Woodsman's first level, 11, which every later build reads.

Key order was checked as written: equal on every build after the fix to the
weapon kinds of `tempest_drops`.

### `_customblocks.json`

Written by the facts pass with the old and the new readers on the same bundle:

- **1.22: byte-identical**.
- **1.00: not identical**, by exactly the rows above: 11 facts gained
  (`boss_rules`, `class_drops`, `coral_kid_swaps`, `crop_rules`, `lab_board`,
  `recipe_rules`, `summoning_discounts`, `tempest_drops`, `tome_rules`,
  `weekly_shop_picks`, `worship_enemies`), and `arcade_grants` and
  `npc_appearance` differing as described.

### The 93 hand readers, and why no shape fits

| Why | Facts |
|---|---|
| **Draws.** The fact is the odds of a draw tree or the roll reader (`core.extract.rolls`). `Run` runs a formula at chosen inputs; a run with stubbed draws (`Rolls`) is not built. | `alchemy_shop_rewards`, `birthday_card`, `birthday_gift`, `boost_cog_roll`, `card_packs`, `crossover_rewards`, `event_box_drop`, `event_boxes`, `event_pet_gambles`, `guild_giftbox`, `item_uses`, `level_up_gift`, `monument_reward_waves`, `obol_reroll`, `post_office_rewards`, `star_sign_drops` (16) |
| **A term of a larger formula.** The table is one term of what the game computes, named by how it is written (`sub_expression`), beside the block's rules. No shape names one term inside a formula. | `anvil_rules`, `breeding_rules`, `coin_drop_rule`, `companion_food`, `egg_rules`, `gem_cost_rule`, `harvest_rules`, `killroy_rule`, `killroy_shop`, `log_rules`, `lore_page_read`, `msa_bonuses`, `obol_rules`, `post_office_streak`, `stat_formulas` (15) |
| **Found by position.** The code is located by a byte range between tree nodes: a scene's span to the next scene, a handler's window, the pushes before a picture, the lines a speaker's push places. A shape's scope is a function, not a range. | `anvil_recipe_unlocks`, `boss_rules`, `companion_legacy_odds`, `companion_odds`, `dialogue`, `dungeon_kills`, `frog_cauldron`, `justice_rules`, `lab_board`, `scene_monsters`, `scene_pictures`, `scene_portals` (12) |
| **Joined from parts that are not shapes.** Several rules in different places, each read on the canonical tree by a pattern (`links.read_on`) and a walk around it: a chain read link by link, a guard climbed to, a list beside a test. A `Join` of these would hold hand parts. | `arcade_ball`, `arcade_grants`, `class_drops`, `darts_rules`, `emporium_unlocks`, `enemy_rules`, `equinox_upgrade_max`, `event_names`, `event_screen`, `event_status`, `forge_card_drop`, `island_expeditions`, `jackpot_pity`, `killroy_room`, `screen_formulas`, `spelunking_auto_mode`, `summoning_stones`, `talent_bonus_rules`, `talent_book_conditions`, `talent_enhancement_thresholds`, `talent_max_routes`, `talent_picks`, `tempest_drops`, `upgrade_vault_rules` (24) |
| **A screen's layout or list.** The record is built by walking what a screen pushes and draws, in order: slots by their pushes, positions by their draw calls, names by their lists. | `armory_fills`, `button_bonuses`, `cog_boost_areas`, `colosseum_chests`, `command_rank_order`, `coral_ninja_unlocks`, `daily_dig`, `dungeon_ranks`, `flag_board`, `flurbo_shop_locks`, `fractal_island`, `gallery_bonuses`, `master_class_tasks`, `mega_rewards`, `minigame_upgrades`, `orblet_glorification`, `orion_poppy_bonuses`, `refinery_unlocks`, `royal_statues`, `skill_mastery`, `snail_ranks`, `sneaking_mastery_loot`, `sneaking_mastery_scaling`, `star_sign_keys`, `upgrade_vault_hints`, `weekly_shop_picks` (26) |

Every one reads the syntax tree or the canonical tree through the shared
helpers, so its values are marked.

### Speed

Searches that canonicalised the code around every occurrence of a common name
were narrowed to the expression around it (`links.climb`), and
`code_literals.function_body` finds a block by its name's bytes instead of a
query over the whole tree (2.5 s to about 10 ms a call). Each rewritten reader's own
work on 1.22 takes under 3.5 s; the slowest facts (`frog_cauldron`, `dialogue`) keep
the whole-tree queries they had, as does the roll reader in `event_boxes`.
