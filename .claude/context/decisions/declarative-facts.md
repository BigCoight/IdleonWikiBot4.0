# Every fact declarative, through one shapes library

Rulings made by the maintainer on 2026-10-27, before any code was written.

## The picks stay text in this task

`weekly_shop_picks` keeps each pick as the push's code, written as the bundle
writes it. `repos/world_2/weekly_battles/weekly_shop_pick_facts.py` runs it with
`run_rule`. Turning the picks into rule records changes that repository and the
fact's output. That work belongs with the repositories, not here: here, output
stays identical.

## The library pieces

- `Screen(holds)` (`facts/shapes/anchors.py`): every behaviour whose prototype
  holds each anchor, each read as one whole scope. The pieces decide which one
  it is. This replaces `behaviour_prototype(..., "scripts.ActorEvents_N")`, the
  hand-written `_screen` helpers and the behaviour query strings.
- `Pushed` (`facts/shapes/scratch.py`): a hole that holds a `_GenINFO` index and
  reads it as that push in the behaviour that holds the match. It is counted by
  `core/extract/pushed.py` (its order and its refusals), so no fact works out a
  position with byte arithmetic.
- `Each(into=, keyed=)` (`facts/shapes/pieces.py`): the matches as rows, or as
  a mapping keyed by one hole. A key that reads two ways refuses. With these,
  the record comes straight from the holes, and a `record=` callback is needed
  only where the record is not the holes.
- `Int()` / `Number()` take no bounds by default. A bound is written only where
  the game's code fixes it. A piece that matches twice once its bound is gone
  gets more context, not the bound back.
- `Formula` and `Spliced` (holes that read code as written) move to
  `facts/shapes/written.py`, which keeps `holes.py` under its size cap.

## Proof

Each conversion is checked with `extract --facts-only` on the archived 1.24, 1.22 and 1.00 bundles (`--archive-root` as an absolute path: a relative one, run from a code copy, reads the Steam build for every label),
run from a copy of `main`'s code and again from the branch's. The two
`_customblocks.json` files are compared fact by fact.

## One-off logic stays a function

Ruled by the maintainer, 2026-10-27, after the first readers were converted. A
piece enters the library only when two facts use it. A reader whose logic no
second fact shares stays a function. It is listed below with its reason, and
uses the shared helpers (screens, pushes, rules, the standard refusal wording,
no invented bounds). A one-off declared piece adds about as much code to the
library as it removes from the fact.

## The readers kept as functions

These 76 modules keep a hand reader, because no second fact shares its logic.
Each uses the shared pieces where they fit (`exactly_one`, screens, rule sets,
pushes). Each moves to a shape when a second fact needs the same logic.

**The record is what the game's code does when run.** These follow a code path,
run a drawing, or lay out a board, as the game would:
`arcade_ball`, `darts_rules`, `killroy_room_rules`, `killroy_shop_rules`,
`justice_rules`, `boss_rules`, `enemy_rules`, `spelunking_auto_mode`,
`skill_mastery` (its lists sit at `_GenINFO` positions typed by hand, 95 to 113),
`kill_time`, `obol_reroll`, `frog_cauldron`, `event_minigames`,
`forge_card_drop`, `lab_board`, `flag_board`.

**A roll tree, picked out by item-specific logic.** The roll reader reads the
draws; the fact picks which branch, loop or handler holds them:
`card_packs`, `event_boxes`, `item_uses`, `event_box_drop`, `random_event_loot`,
`crossover_rewards`, `daily_dig`, `class_drops`, `star_sign_drops`,
`boost_cog_roll`, `level_up_gift`, `birthday_gift`, `event_pet_gambles`,
`companion_legacy_odds`, `companion_odds` (a byte window and typed counts),
`sneaking_mastery_loot`, `summoning_stones`, `alchemy_shop_rewards`,
`mega_rewards`.

**Several readings joined, or read, by this fact's own rule:**
`tempest_drops`, `friend_bonuses`, `crop_rules`, `armory_fills`,
`royal_guardian_screens`, `event_state`, `scene_monsters`, `scene_portals`,
`dialogue`, `talent_bonus_rules`, `talent_book_conditions`,
`anvil_recipe_unlocks`, `emporium_unlocks`, `equinox_upgrade_max`,
`god_rank_terms`, `talent_max_routes`, `monument_reward_waves`,
`upgrade_vault_rules`, `gallery_bonuses`, `orion_poppy_bonuses`,
`button_bonuses`, `lore_page_read`, `sneaking_mastery_scaling`,
`colosseum_chests`, `flurbo_shop_locks`, `dungeon_kills`, `arcade_grants`,
`post_office_rewards`, `msa_bonuses`, `island_expeditions` (its lists at
positions typed by hand), `fractal_island`, `star_sign_keys`,
`minigame_upgrades`, `cog_areas`, `upgrade_vault_hints`. Also `table_rules`'
`egg_rules`, `killroy_rule(s)`, `anvil_rules` and `harvest_rules`: a rule's
inputs are read from another rule or from the expression's text.

**One-off arithmetic or another source:**
`flurbo_keychains` (tiers from 1 where the code counts from 0, checked against
the row count), `bell_actions` (tells its lists apart by content),
`away_candy_talent` (the items run one past the highest band),
`dungeon_ranks` (the asset manifest, not the code), `obol_rules` (two rules are
one draw's arguments).

## Every reader declared (supersedes "One-off logic stays a function")

Ruled by the maintainer, 2026-10-27, after the first part merged. Every hand
reader becomes a declaration, and a piece only one fact needs is built for it.
The list above becomes the work list. A reader stays a function only where the
value does not come from the game's code (`dungeon_ranks` reads the asset
manifest), and the final named list says why.

## The final named list

Every fact is declared. One reader stays a function, because its value is not
in the game's code:

- `dungeon_ranks`: the dungeon ranks are read from the asset manifest.

How the readers were declared, for the review: most are written with patterns
and record pieces in `facts/shapes/`. Readers whose logic no second fact shares
(rule runners, boards, roll trees, `event_minigames`) were moved whole into a
shape of their own under `facts/shapes/one/`, and their fact declares that shape.
The move relocates the logic without rewriting it; each such shape is a
candidate for patterns when its fact next changes. The library catalogue lists
`facts/shapes/one` by one line, as those shapes are not shared.

## The one-fact shapes as patterns

Ruled by the maintainer, 2026-10-28, before the rewrite of `facts/shapes/one/`.

- **A pattern's local holds across one reading.** Once a pattern the reading
  accepts binds a minifier's local (`i`), every later pattern of the same
  reading matches only that code local (`facts/shapes/pattern.py`:
  `one_reading`, `hold`). Chosen over declaring each local by what it is (a
  handler's parameter): it needs no declaration and covers every pattern that
  names a local. On 1.24 the gift chain's `20 > Lv0[i]` binds `i`, so
  `$n == i` reads `4 == i` and refuses `9 == j`.
- **`scene_monsters`' drops are read by guard**, not by a byte window after a
  map test: a monster call is a map's drop where that map's test guards it.
  The window gave two rows no guard holds (216 `Pet5`, a pet summon after a
  `216 == CurrentMap &&` that guards a weapon swap; 72 `moonman`, guarded by
  `_GenINFO[72]`) and missed the cave monsters a `216 == CurrentMap` branch
  spawns. The changed rows on 1.24, 1.22 and 1.00 are listed with the proof,
  beside the `== i` correction; the maps they move on the worlds subject are
  216 and 72.
