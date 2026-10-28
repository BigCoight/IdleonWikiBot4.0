# Facts in their places

`facts/` moves from its old folders (`world1`…`world7`, `misc`, `enemy`, `item`, `arcade`, `weeklyboss`, `dungeons`) to the places of `overrides/layout/places.toml`, as `repos/`, `models/` and `subjects/` did (`places.md`). `facts/shapes/` stays: it is the library.

## Measured (main c4568f173, 2026-10-28)

205 fact modules outside `facts/shapes/` declare 276 facts. Placed by the repositories importing them: 177 read at one place; 8 at several places sharing a folder (`cavern_rules`: `the_caverns` and `the_caverns/the_well`); 9 at places sharing none; 11 read by no placed repository (`repos/_core`, subjects, core). 12 modules hold more than one fact; `world7/table_rules.py` holds 57 rules facts read at 31 places.

## Rulings (the maintainer, 2026-10-28)

1. **Each fact declares its place**: `Fact(place=Place("Sneaking"))`, the repositories' `Place`. A module sits where its facts' places sit; a module whose facts name different places is split, one module per place. The planner (`core/tools/move_places/`) refuses a module whose facts disagree.
2. **A fact's place is the system whose code it reads**: the screen or system the code belongs to, not the repositories that read the record. A fact whose code belongs to several systems sits in their deepest shared folder. The nine read across worlds (`orion_poppy_bonuses`, `omega_ball_drop`, `menagerie_max_levels`, `tier_chains`, `cauldron_names`, `enemy_rules`, `royal_guardian_rules`, `royal_guardian_screens`, and `table_rules`' facts) are each placed by the code they read.
3. **`table_rules.py` splits per fact**: one module per fact, named by the fact's `name` (`facts/world_2/arcade/arcade_cost_rule.py`), at its system's place (the maintainer's ruling, relayed by W115: `ARCADE_COST` and `ARCADE_BONUS` beside the Arcade's facts). W115 edits those two declarations; the branch merging second takes the other's version at the new path.

Proof: facts-only byte-identical on 1.24, 1.22 and 1.00, every fact name unchanged, so the histories stand.

## Placement plan (for sign-off)

The 177 modules read at one place take that place (the reading repository's system is the one whose code the fact reads in every case checked). The rest, by the code each reads:

| Fact module or fact | Place | Code it reads |
| --- | --- | --- |
| `flurbo_keychains` | Dungeons / Keychains | the Flurbo Shop's keychain rows |
| `away_candy_talent`, `talent_max_routes` | Talents | the away-time branch; talents' level caps |
| `library_book_max`, `talent_book_conditions` | Talent Book Library | the library's book level; the book hand-over checks |
| `liquid_shop_book_levels`, `cauldron_names` | Alchemy | `_customEvent_AlchShopPurchase`; the cauldron screen |
| `random_event_loot` | Random Events | the random event boss's drops |
| `game_math`, `one_time_updates`, `rule_calls`, `LOG_RULES` | Rules | the logarithms; `DoOnceREAL`; the rules' called branches |
| `singularity_rules` | Coral Reef / Coral Kid | the Transmute branch |
| `boss_rules` / `enemy_rules`, `COIN_DROP`, `GIANT_MOB` | Bosses / Enemies | boss and monster code |
| `omega_ball_drop` | Enemies | the kill handler (the item is the Arcade's) |
| `tier_chains` (split) | Sailing; Post Office | the chest tiers; the order streaks |
| `skill_mastery` | Rift / Skill Mastery | the Rift's lists |
| `gaming_layout` | Gaming (Palette and Superbits) | both screens |
| `cavern_rules` | The Caverns | `_customBlock_Holes` |
| `coral_rules` | Coral Reef (Coral Kid and Dancing Coral) | both |
| `menagerie_rules`, `menagerie_max_levels` | Luminous Menagerie | `_customBlock_MenagerieStuff` |
| `red_jelly_reread` | Jelly Operation | the Red Jellyfish |
| `lore_page_read` | Spelunking / Spelunking Lore | the page stack |
| `royal_guardian_screens` (split) | Royal Statues; Orblet Market; Royal Armory | each screen |
| `ORBLET_MARKET_RULES` | Orblet Market | its block |
| `ROYAL_GUARDIAN_RULES` | Royal Statues and Royal Armory (World 6) | the `RoyalG` block: statue odds, flairs, outposts, Command Rank |
| `orion_poppy_bonuses` (split into `orion_bonuses`, `poppy_bonuses`) | Orion; Poppy | each its own upgrade screen |
| `table_rules`' facts | each its block's system | e.g. `ARCADE_COST`/`ARCADE_BONUS` Arcade, `TOME_POINTS` Tome, `STACK_CAP` Items, `HARVEST_RULES` Skills, `GEM_COST` Gem Shop, `BUTTON_RULES` The Button, `ARCANE_*` Tesseract, `MARKET_COST` Farming / Farming Market |

A fact whose code is several systems' own declares them all (`place=(Place("Royal Statues"), Place("Royal Armory"))`) and sits in their deepest shared folder; a set sharing no folder is refused.

Signed off by the maintainer, 2026-10-28. `orion_poppy_bonuses` is split into `orion_bonuses` and `poppy_bonuses` (the maintainer's choice): the one fact whose name changes, its history starting again under the two names; each new record equals its half of the old one on every build compared.
