# Hardcoding survey on main (2c61af53), 2026-10-27

Read-only. Kinds per layer: module-level UPPER constants by value type; inline numbers other than 0, 1, -1, 2, 100 by position (a literal inside a `facts/shapes` call is a shape anchor); the brief's patterns; `Any`/`object` annotations. Then every subject file by count.

- `constants.toml`: 209 game-claim, 101 bot-parameter, 57 pending, 3 wiki-choice.
- `ported_rules.toml`: 28 rules (Holes 21, Holes2 3, Sailing 4).
- Models' 406 inline arguments are mostly `at(n)`: a column position in a section row, checked by `update_day.width_changes`.

| kind | (root) | core | core/app | core/bonuses | core/cli | core/coverage | core/diff | core/export | core/extract | core/harness | core/logic | core/naming | core/save | core/server | core/sprites | core/store | core/tools | core/wiki | facts | models | repos | subjects | total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Any/object | 0 | 0 | 101 | 14 | 17 | 23 | 73 | 51 | 209 | 13 | 38 | 2 | 18 | 34 | 2 | 80 | 216 | 373 | 361 | 41 | 431 | 1076 | 3173 |
| const: call | 2 | 0 | 13 | 14 | 7 | 5 | 23 | 6 | 26 | 1 | 83 | 15 | 5 | 1 | 0 | 15 | 62 | 62 | 438 | 9 | 313 | 67 | 1167 |
| const: collection | 0 | 0 | 4 | 0 | 1 | 0 | 0 | 0 | 7 | 0 | 2 | 0 | 0 | 11 | 1 | 9 | 4 | 6 | 107 | 3 | 31 | 17 | 203 |
| const: dict | 0 | 0 | 9 | 4 | 2 | 0 | 11 | 1 | 6 | 1 | 20 | 1 | 0 | 2 | 0 | 5 | 17 | 27 | 29 | 3 | 32 | 60 | 230 |
| const: number | 0 | 0 | 19 | 1 | 12 | 6 | 10 | 10 | 25 | 2 | 22 | 9 | 3 | 4 | 10 | 22 | 57 | 48 | 30 | 11 | 117 | 48 | 466 |
| const: numbers | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 2 | 2 | 6 | 13 | 20 | 3 | 80 | 32 | 161 |
| const: other | 18 | 0 | 5 | 1 | 5 | 3 | 4 | 4 | 32 | 1 | 4 | 0 | 0 | 4 | 1 | 16 | 39 | 18 | 17 | 1 | 10 | 8 | 191 |
| const: string | 1 | 0 | 11 | 11 | 12 | 3 | 13 | 16 | 63 | 2 | 35 | 10 | 4 | 13 | 2 | 59 | 34 | 93 | 219 | 20 | 230 | 85 | 936 |
| const: strings | 0 | 0 | 7 | 9 | 7 | 0 | 5 | 5 | 19 | 1 | 9 | 2 | 0 | 3 | 3 | 29 | 39 | 32 | 65 | 0 | 90 | 35 | 360 |
| functions > 6 params | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 11 | 7 | 1 | 0 | 4 | 3 | 42 |
| id prefix test | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 4 | 3 | 0 | 2 | 8 | 19 |
| inline: argument | 0 | 0 | 6 | 0 | 5 | 0 | 2 | 3 | 11 | 0 | 4 | 4 | 0 | 0 | 5 | 14 | 34 | 42 | 25 | 406 | 68 | 45 | 674 |
| inline: arithmetic | 0 | 0 | 4 | 0 | 7 | 4 | 2 | 7 | 28 | 0 | 6 | 2 | 0 | 1 | 10 | 18 | 27 | 41 | 6 | 12 | 39 | 166 | 380 |
| inline: comparison | 0 | 0 | 14 | 0 | 3 | 2 | 3 | 3 | 8 | 0 | 6 | 3 | 0 | 7 | 0 | 3 | 12 | 14 | 40 | 2 | 12 | 24 | 156 |
| inline: default | 0 | 0 | 3 | 0 | 0 | 0 | 4 | 1 | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 4 | 0 | 1 | 1 | 1 | 19 |
| inline: index | 1 | 0 | 24 | 4 | 17 | 0 | 3 | 8 | 27 | 3 | 11 | 7 | 0 | 1 | 2 | 22 | 58 | 27 | 93 | 13 | 47 | 5 | 373 |
| inline: other | 0 | 0 | 2 | 0 | 0 | 0 | 2 | 0 | 1 | 0 | 23 | 1 | 0 | 0 | 1 | 6 | 15 | 5 | 9 | 110 | 52 | 86 | 313 |
| inline: return | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 3 | 5 |
| inline: shape anchor | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 531 | 0 | 0 | 0 | 533 |
| lookup dict | 0 | 0 | 3 | 2 | 1 | 0 | 5 | 0 | 6 | 0 | 8 | 0 | 0 | 2 | 0 | 0 | 9 | 18 | 6 | 0 | 13 | 42 | 115 |
| names list (4+) | 0 | 0 | 14 | 9 | 11 | 1 | 12 | 2 | 21 | 1 | 34 | 5 | 1 | 2 | 0 | 11 | 77 | 54 | 80 | 19 | 20 | 37 | 411 |
| nested numeric index | 0 | 0 | 0 | 8 | 0 | 0 | 0 | 0 | 2 | 0 | 10 | 0 | 3 | 0 | 0 | 6 | 19 | 1 | 15 | 2 | 23 | 8 | 97 |
| page anchor | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 2 |
| png name | 0 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 5 | 12 | 43 | 11 | 0 | 3 | 138 | 219 |
| regex | 0 | 1 | 13 | 10 | 6 | 6 | 19 | 4 | 14 | 0 | 64 | 12 | 4 | 3 | 0 | 12 | 118 | 107 | 16 | 3 | 37 | 80 | 529 |
| scaling name | 0 | 0 | 1 | 3 | 0 | 0 | 2 | 0 | 1 | 0 | 4 | 0 | 0 | 0 | 0 | 1 | 4 | 32 | 15 | 30 | 5 | 51 | 149 |
| time unit | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 1 | 45 | 1 | 1 | 4 | 59 |

## subjects, per file (inline numbers, constants, patterns, Any)
world_5/sailing/sailing.py | inline=25 | const=15 | patterns=12 | any=23
world_5/the_caverns/buff_caverns.py | inline=26 | const=4 | patterns=9 | any=13
world_5/the_caverns/workshop.py | inline=23 | const=10 | patterns=1 | any=8
world_5/the_caverns/villagers.py | inline=29 | const=3 | patterns=0 | any=1
account/gem_shop/limited_specials.py | inline=3 | const=6 | patterns=19 | any=5
cards/card_packs/card_pack.py | inline=7 | const=10 | patterns=10 | any=12
world_5/divinity/divinity.py | inline=11 | const=6 | patterns=10 | any=9
world_5/the_caverns/scaling.py | inline=21 | const=1 | patterns=1 | any=1
world_7/coral_reef/coral_reef.py | inline=3 | const=9 | patterns=11 | any=22
world_5/gaming/gaming.py | inline=6 | const=5 | patterns=11 | any=20
world_4/cooking/cooking.py | inline=10 | const=7 | patterns=4 | any=18
account/tasks/tasks.py | inline=7 | const=5 | patterns=7 | any=16
world_7/jelly_operation/jelly_operator.py | inline=9 | const=5 | patterns=5 | any=17
account/tome/tome.py | inline=14 | const=2 | patterns=1 | any=8
world_3/construction/construction.py | inline=2 | const=5 | patterns=10 | any=33
world_6/compass/windwalker.py | inline=0 | const=8 | patterns=9 | any=23
account/pet_mart/pet_mart.py | inline=4 | const=8 | patterns=4 | any=13
world_1/dungeons/dungeons.py | inline=4 | const=3 | patterns=9 | any=12
world_7/minehead/minehead.py | inline=4 | const=6 | patterns=6 | any=6
world_7/sushi_station/sushi_station.py | inline=10 | const=3 | patterns=3 | any=9
world_6/royal_armory/fills.py | inline=13 | const=2 | patterns=0 | any=1
world_2/arcade/arcade.py | inline=1 | const=5 | patterns=8 | any=23
world_6/tesseract/tesseract.py | inline=6 | const=5 | patterns=3 | any=4
world_7/luminous_menagerie/menagerie.py | inline=0 | const=4 | patterns=10 | any=4
account/upgrade_vault/upgrade_vault.py | inline=1 | const=4 | patterns=8 | any=9
world_2/obols/obols.py | inline=1 | const=6 | patterns=6 | any=14
world_3/atom_collider/atom_collider.py | inline=4 | const=5 | patterns=4 | any=7
world_5/the_caverns/monuments.py | inline=0 | const=8 | patterns=5 | any=18
world_6/farming/farming.py | inline=2 | const=7 | patterns=4 | any=17
talents/classes/classes.py | inline=2 | const=5 | patterns=4 | any=9
_core/bonus_curves.py | inline=0 | const=2 | patterns=8 | any=9
_core/shared.py | inline=5 | const=2 | patterns=3 | any=7
account/minigames/minigames.py | inline=8 | const=2 | patterns=0 | any=8
world_4/breeding/breeding.py | inline=0 | const=2 | patterns=8 | any=16
world_4/breeding/breeding_tables.py | inline=4 | const=4 | patterns=2 | any=7
world_7/research/research.py | inline=0 | const=3 | patterns=7 | any=7
account/tournament/tournament.py | inline=2 | const=5 | patterns=2 | any=14
events/page.py | inline=2 | const=3 | patterns=4 | any=12
items/item_source.py | inline=0 | const=7 | patterns=2 | any=10
world_2/poppy/poppy.py | inline=0 | const=4 | patterns=5 | any=4
world_3/bubba/bubba.py | inline=2 | const=3 | patterns=4 | any=7
world_5/the_caverns/camp.py | inline=6 | const=3 | patterns=0 | any=4
world_5/the_caverns/layers.py | inline=7 | const=2 | patterns=0 | any=1
enemies/bosses/boss.py | inline=1 | const=3 | patterns=4 | any=11
events/box_text.py | inline=6 | const=0 | patterns=2 | any=6
world_1/dungeons/dungeon.py | inline=0 | const=1 | patterns=7 | any=10
world_3/trapping/trapping.py | inline=1 | const=5 | patterns=2 | any=9
world_3/worship/worship.py | inline=2 | const=1 | patterns=5 | any=12
world_6/sneaking/sneaking.py | inline=2 | const=4 | patterns=2 | any=24
world_7/legend_talents/legend_talents.py | inline=0 | const=4 | patterns=4 | any=5
world_7/the_clamworks/clamworks.py | inline=1 | const=4 | patterns=3 | any=8
account/guild_bonuses/guilds.py | inline=0 | const=3 | patterns=4 | any=12
account/pack_mule/pack_mule.py | inline=1 | const=5 | patterns=1 | any=5
all_systems/bonus_list.py | inline=0 | const=3 | patterns=4 | any=10
general/maps/worlds.py | inline=0 | const=6 | patterns=1 | any=24
talents/talent.py | inline=1 | const=4 | patterns=2 | any=20
world_1/forge/forging.py | inline=0 | const=2 | patterns=5 | any=8
world_2/post_office/post_office.py | inline=1 | const=2 | patterns=4 | any=13
world_4/laboratory/laboratory.py | inline=0 | const=3 | patterns=4 | any=15
world_6/grimoire/grimoire.py | inline=0 | const=4 | patterns=3 | any=2
world_6/royal_armory/royal_armory.py | inline=2 | const=4 | patterns=1 | any=9
world_7/spelunking/shop.py | inline=3 | const=4 | patterns=0 | any=3
enemies/enemy.py | inline=0 | const=4 | patterns=2 | any=4
items/item_extras.py | inline=0 | const=1 | patterns=5 | any=9
world_1/orion/orion.py | inline=0 | const=2 | patterns=4 | any=2
world_5/gaming/upgrades.py | inline=0 | const=0 | patterns=6 | any=0
account/friends/friend_bonuses.py | inline=2 | const=0 | patterns=3 | any=6
account/gem_shop/gemshop.py | inline=0 | const=4 | patterns=1 | any=5
account/pets/event_pets.py | inline=5 | const=0 | patterns=0 | any=3
account/tournament/leaderboards.py | inline=2 | const=2 | patterns=1 | any=13
all_systems/royal_guardian.py | inline=3 | const=1 | patterns=1 | any=11
enemies/enemy_drops.py | inline=0 | const=5 | patterns=0 | any=10
items/item.py | inline=0 | const=2 | patterns=3 | any=2
world_1/colosseum/colosseum.py | inline=0 | const=2 | patterns=3 | any=7
world_2/weekly_battles/weekly_battles.py | inline=0 | const=3 | patterns=2 | any=13
world_4/laboratory/lab_rotation.py | inline=0 | const=3 | patterns=2 | any=6
world_4/rift/the_rift.py | inline=0 | const=0 | patterns=5 | any=4
world_6/sneaking/beanstalk.py | inline=3 | const=1 | patterns=1 | any=6
account/pack_mule/pack_mule_hard.py | inline=0 | const=3 | patterns=1 | any=0
items/skeleton_key.py | inline=0 | const=2 | patterns=2 | any=2
items/vendors/vendors.py | inline=0 | const=1 | patterns=3 | any=1
talents/talent_book_library/talent_book_library.py | inline=2 | const=1 | patterns=1 | any=8
world_7/big_fish/big_fish.py | inline=3 | const=1 | patterns=0 | any=2
_core/editions.py | inline=1 | const=1 | patterns=1 | any=14
general/maps/area.py | inline=0 | const=2 | patterns=1 | any=9
general/maps/portal_requirements.py | inline=0 | const=3 | patterns=0 | any=7
world_1/anvil/anvil.py | inline=0 | const=1 | patterns=2 | any=6
world_1/dungeons/dungeon_items.py | inline=0 | const=1 | patterns=2 | any=2
world_1/stamps/stamps.py | inline=0 | const=2 | patterns=1 | any=4
world_1/star_signs/star_signs.py | inline=0 | const=2 | patterns=1 | any=8
world_2/island_expeditions/islands.py | inline=0 | const=2 | patterns=1 | any=4
world_2/killroy/killroy.py | inline=0 | const=3 | patterns=0 | any=8
world_3/equinox/equinox.py | inline=0 | const=1 | patterns=2 | any=8
world_5/gaming/superbits.py | inline=1 | const=2 | patterns=0 | any=1
_core/bonus_entries.py | inline=0 | const=0 | patterns=2 | any=11
account/character_slots/mechanics.py | inline=1 | const=0 | patterns=1 | any=7
account/pets/companion.py | inline=0 | const=2 | patterns=0 | any=6
general/skills/skilling.py | inline=0 | const=1 | patterns=1 | any=11
items/item_uses.py | inline=0 | const=1 | patterns=1 | any=2
npcs/npc.py | inline=0 | const=1 | patterns=1 | any=4
world_2/alchemy/alchemy.py | inline=0 | const=1 | patterns=1 | any=20
world_2/bonus_ballot/bonus_ballot.py | inline=0 | const=1 | patterns=1 | any=1
world_4/rift/skill_mastery/skill_mastery.py | inline=0 | const=1 | patterns=1 | any=10
world_5/gaming/palette.py | inline=0 | const=0 | patterns=2 | any=2
world_6/summoning/summoning.py | inline=0 | const=2 | patterns=0 | any=9
world_7/meritocracy/multi_meritocracy.py | inline=0 | const=1 | patterns=1 | any=1
world_7/spelunking/tables.py | inline=0 | const=1 | patterns=1 | any=6
world_7/the_button/button.py | inline=0 | const=1 | patterns=1 | any=5
_core/boxes.py | inline=0 | const=1 | patterns=0 | any=7
account/pack_mule/pack_mule_search.py | inline=1 | const=0 | patterns=0 | any=0
enemies/masterclass_drops.py | inline=0 | const=1 | patterns=0 | any=6
events/event_shop/event_shop.py | inline=0 | const=0 | patterns=1 | any=10
general/random_events/random_events.py | inline=0 | const=0 | patterns=1 | any=3
npcs/npc_dialogue.py | inline=0 | const=1 | patterns=0 | any=5
npcs/quests/quest.py | inline=0 | const=1 | patterns=0 | any=2
world_1/anvil/item_recipe.py | inline=0 | const=1 | patterns=0 | any=4
world_5/the_caverns/page.py | inline=0 | const=0 | patterns=1 | any=20
world_7/spelunking/auto.py | inline=1 | const=0 | patterns=0 | any=4
world_7/spelunking/rocks.py | inline=0 | const=0 | patterns=1 | any=3
world_7/zenith_market/zenith_market.py | inline=0 | const=0 | patterns=1 | any=0
__init__.py | inline=0 | const=0 | patterns=0 | any=0
_core/__init__.py | inline=0 | const=0 | patterns=0 | any=0
_core/bonus_systems.py | inline=0 | const=0 | patterns=0 | any=1
_core/uses.py | inline=0 | const=0 | patterns=0 | any=4
account/__init__.py | inline=0 | const=0 | patterns=0 | any=0
account/character_slots/__init__.py | inline=0 | const=0 | patterns=0 | any=0
account/friends/__init__.py | inline=0 | const=0 | patterns=0 | any=0
account/gem_shop/__init__.py | inline=0 | const=0 | patterns=0 | any=0
account/guild_bonuses/__init__.py | inline=0 | const=0 | patterns=0 | any=0
account/minigames/__init__.py | inline=0 | const=0 | patterns=0 | any=0
account/pack_mule/__init__.py | inline=0 | const=0 | patterns=0 | any=0
account/pet_mart/__init__.py | inline=0 | const=0 | patterns=0 | any=0
account/pets/__init__.py | inline=0 | const=0 | patterns=0 | any=0
account/tasks/__init__.py | inline=0 | const=0 | patterns=0 | any=0
account/tome/__init__.py | inline=0 | const=0 | patterns=0 | any=0
account/tournament/__init__.py | inline=0 | const=0 | patterns=0 | any=0
account/tournament/raid_odds.py | inline=0 | const=0 | patterns=0 | any=0
account/upgrade_vault/__init__.py | inline=0 | const=0 | patterns=0 | any=0
all_systems/__init__.py | inline=0 | const=0 | patterns=0 | any=0
all_systems/bonuses.py | inline=0 | const=0 | patterns=0 | any=3
cards/__init__.py | inline=0 | const=0 | patterns=0 | any=0
cards/card_packs/__init__.py | inline=0 | const=0 | patterns=0 | any=0
enemies/__init__.py | inline=0 | const=0 | patterns=0 | any=0
enemies/bosses/__init__.py | inline=0 | const=0 | patterns=0 | any=0
enemies/enemy_places.py | inline=0 | const=0 | patterns=0 | any=0
enemies/enemy_stats.py | inline=0 | const=0 | patterns=0 | any=2
events/__init__.py | inline=0 | const=0 | patterns=0 | any=0
events/birthday_card.py | inline=0 | const=0 | patterns=0 | any=4
events/event_shop/__init__.py | inline=0 | const=0 | patterns=0 | any=0
general/__init__.py | inline=0 | const=0 | patterns=0 | any=0
general/maps/__init__.py | inline=0 | const=0 | patterns=0 | any=0
general/random_events/__init__.py | inline=0 | const=0 | patterns=0 | any=0
general/skills/__init__.py | inline=0 | const=0 | patterns=0 | any=0
items/__init__.py | inline=0 | const=0 | patterns=0 | any=0
items/equipment_sets/__init__.py | inline=0 | const=0 | patterns=0 | any=0
items/equipment_sets/set_bonuses.py | inline=0 | const=0 | patterns=0 | any=4
items/vendors/__init__.py | inline=0 | const=0 | patterns=0 | any=0
npcs/__init__.py | inline=0 | const=0 | patterns=0 | any=0
npcs/quests/__init__.py | inline=0 | const=0 | patterns=0 | any=0
plumbing/__init__.py | inline=0 | const=0 | patterns=0 | any=0
plumbing/text/__init__.py | inline=0 | const=0 | patterns=0 | any=0
plumbing/text/glyphs.py | inline=0 | const=0 | patterns=0 | any=4
talents/__init__.py | inline=0 | const=0 | patterns=0 | any=0
talents/classes/__init__.py | inline=0 | const=0 | patterns=0 | any=0
talents/talent_book_library/__init__.py | inline=0 | const=0 | patterns=0 | any=0
talents/talent_tab.py | inline=0 | const=0 | patterns=0 | any=5
world_1/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_1/anvil/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_1/colosseum/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_1/dungeons/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_1/forge/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_1/orion/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_1/stamps/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_1/star_signs/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_2/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_2/alchemy/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_2/arcade/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_2/bonus_ballot/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_2/island_expeditions/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_2/killroy/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_2/obols/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_2/poppy/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_2/post_office/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_2/weekly_battles/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_3/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_3/atom_collider/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_3/bubba/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_3/construction/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_3/construction/salt_lick/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_3/construction/salt_lick/salt_lick.py | inline=0 | const=0 | patterns=0 | any=3
world_3/equinox/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_3/trapping/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_3/worship/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_4/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_4/breeding/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_4/cooking/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_4/laboratory/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_4/rift/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_4/rift/skill_mastery/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_5/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_5/divinity/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_5/gaming/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_5/gaming/fertilizer.py | inline=0 | const=0 | patterns=0 | any=2
world_5/sailing/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_5/the_caverns/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_6/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_6/compass/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_6/farming/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_6/grimoire/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_6/royal_armory/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_6/sneaking/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_6/summoning/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_6/tesseract/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_7/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_7/big_fish/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_7/coral_reef/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_7/gallery/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_7/gallery/gallery.py | inline=0 | const=0 | patterns=0 | any=2
world_7/jelly_operation/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_7/legend_talents/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_7/luminous_menagerie/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_7/meritocracy/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_7/minehead/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_7/research/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_7/spelunking/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_7/spelunking/page.py | inline=0 | const=0 | patterns=0 | any=11
world_7/sushi_station/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_7/the_button/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_7/the_clamworks/__init__.py | inline=0 | const=0 | patterns=0 | any=0
world_7/zenith_market/__init__.py | inline=0 | const=0 | patterns=0 | any=0
