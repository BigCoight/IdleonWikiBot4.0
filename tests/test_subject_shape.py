"""Every subject takes the shape `.claude/rules/subjects.md` states; the subjects not yet rebuilt only shrink."""

from __future__ import annotations

from idleonwikibot.core.tools.checks.subject_shape import departures, scan

#: The subject modules not yet in the shape, with how often each departs from it. A rebuilt
#: subject leaves the list; a count only falls; a new subject is written in the shape.
EXCEPTIONS: dict[str, int] = {
    "subjects/_core/bonus_curves.py": 6,
    "subjects/_core/bonus_entries.py": 3,
    "subjects/_core/bonus_systems.py": 2,
    "subjects/_core/boxes.py": 6,
    "subjects/_core/editions.py": 11,
    "subjects/_core/shared.py": 6,
    "subjects/_core/uses.py": 5,
    "subjects/account/character_slots/mechanics.py": 11,
    "subjects/account/friends/friend_bonuses.py": 4,
    "subjects/account/gem_shop/gemshop.py": 4,
    "subjects/account/gem_shop/limited_specials.py": 7,
    "subjects/account/guild_bonuses/guilds.py": 10,
    "subjects/account/minigames/minigames.py": 18,
    "subjects/account/pack_mule/pack_mule.py": 12,
    "subjects/account/pack_mule/pack_mule_hard.py": 1,
    "subjects/account/pet_mart/pet_mart.py": 13,
    "subjects/account/pets/companion.py": 2,
    "subjects/account/pets/event_pets.py": 3,
    "subjects/account/tasks/tasks.py": 20,
    "subjects/account/tome/tome.py": 14,
    "subjects/account/tournament/leaderboards.py": 11,
    "subjects/account/tournament/tournament.py": 20,
    "subjects/account/upgrade_vault/upgrade_vault.py": 20,
    "subjects/all_systems/bonus_list.py": 2,
    "subjects/all_systems/royal_guardian.py": 23,
    "subjects/cards/card_packs/card_pack.py": 23,
    "subjects/enemies/bosses/boss.py": 27,
    "subjects/enemies/enemy.py": 13,
    "subjects/enemies/enemy_drops.py": 20,
    "subjects/enemies/enemy_places.py": 7,
    "subjects/enemies/enemy_stats.py": 5,
    "subjects/enemies/masterclass_drops.py": 5,
    "subjects/events/birthday_card.py": 4,
    "subjects/events/event_shop/event_shop.py": 4,
    "subjects/events/page.py": 16,
    "subjects/general/maps/area.py": 10,
    "subjects/general/maps/portal_requirements.py": 10,
    "subjects/general/maps/worlds.py": 14,
    "subjects/general/random_events/random_events.py": 4,
    "subjects/general/skills/skilling.py": 6,
    "subjects/items/equipment_sets/set_bonuses.py": 3,
    "subjects/items/item.py": 1,
    "subjects/items/item_source.py": 2,
    "subjects/items/skeleton_key.py": 9,
    "subjects/items/vendors/vendors.py": 5,
    "subjects/npcs/npc.py": 1,
    "subjects/talents/classes/classes.py": 9,
    "subjects/talents/talent.py": 23,
    "subjects/talents/talent_book_library/talent_book_library.py": 22,
    "subjects/talents/talent_tab.py": 2,
    "subjects/world_1/anvil/anvil.py": 12,
    "subjects/world_1/colosseum/colosseum.py": 6,
    "subjects/world_1/dungeons/dungeon.py": 20,
    "subjects/world_1/dungeons/dungeon_items.py": 3,
    "subjects/world_1/dungeons/dungeons.py": 27,
    "subjects/world_1/forge/forging.py": 15,
    "subjects/world_1/orion/orion.py": 9,
    "subjects/world_1/stamps/stamps.py": 2,
    "subjects/world_1/star_signs/star_signs.py": 11,
    "subjects/world_2/alchemy/alchemy.py": 15,
    "subjects/world_2/bonus_ballot/bonus_ballot.py": 2,
    "subjects/world_2/island_expeditions/islands.py": 3,
    "subjects/world_2/killroy/killroy.py": 6,
    "subjects/world_2/obols/obols.py": 12,
    "subjects/world_2/poppy/poppy.py": 14,
    "subjects/world_2/post_office/post_office.py": 18,
    "subjects/world_2/weekly_battles/weekly_battles.py": 15,
    "subjects/world_3/atom_collider/atom_collider.py": 9,
    "subjects/world_3/bubba/bubba.py": 13,
    "subjects/world_3/construction/construction.py": 43,
    "subjects/world_3/construction/salt_lick/salt_lick.py": 6,
    "subjects/world_3/equinox/equinox.py": 8,
    "subjects/world_3/trapping/trapping.py": 6,
    "subjects/world_3/worship/worship.py": 13,
    "subjects/world_4/breeding/breeding.py": 28,
    "subjects/world_4/breeding/breeding_tables.py": 15,
    "subjects/world_4/cooking/cooking.py": 21,
    "subjects/world_4/laboratory/lab_rotation.py": 8,
    "subjects/world_4/laboratory/laboratory.py": 23,
    "subjects/world_4/rift/skill_mastery/skill_mastery.py": 14,
    "subjects/world_4/rift/the_rift.py": 8,
    "subjects/world_5/divinity/divinity.py": 29,
    "subjects/world_5/gaming/fertilizer.py": 3,
    "subjects/world_5/gaming/gaming.py": 46,
    "subjects/world_5/gaming/palette.py": 13,
    "subjects/world_5/gaming/superbits.py": 3,
    "subjects/world_5/gaming/upgrades.py": 6,
    "subjects/world_5/sailing/sailing.py": 30,
    "subjects/world_5/the_caverns/buff_caverns.py": 9,
    "subjects/world_5/the_caverns/camp.py": 2,
    "subjects/world_5/the_caverns/monuments.py": 8,
    "subjects/world_5/the_caverns/page.py": 34,
    "subjects/world_5/the_caverns/scaling.py": 6,
    "subjects/world_5/the_caverns/villagers.py": 1,
    "subjects/world_5/the_caverns/workshop.py": 19,
    "subjects/world_6/compass/windwalker.py": 18,
    "subjects/world_6/farming/farming.py": 20,
    "subjects/world_6/grimoire/grimoire.py": 6,
    "subjects/world_6/royal_armory/fills.py": 17,
    "subjects/world_6/royal_armory/royal_armory.py": 12,
    "subjects/world_6/sneaking/beanstalk.py": 2,
    "subjects/world_6/sneaking/sneaking.py": 25,
    "subjects/world_6/summoning/summoning.py": 10,
    "subjects/world_6/tesseract/tesseract.py": 4,
    "subjects/world_7/big_fish/big_fish.py": 3,
    "subjects/world_7/coral_reef/coral_reef.py": 30,
    "subjects/world_7/gallery/gallery.py": 4,
    "subjects/world_7/jelly_operation/jelly_operator.py": 29,
    "subjects/world_7/legend_talents/legend_talents.py": 14,
    "subjects/world_7/luminous_menagerie/menagerie.py": 16,
    "subjects/world_7/meritocracy/multi_meritocracy.py": 2,
    "subjects/world_7/minehead/minehead.py": 11,
    "subjects/world_7/research/research.py": 15,
    "subjects/world_7/spelunking/auto.py": 8,
    "subjects/world_7/spelunking/page.py": 16,
    "subjects/world_7/spelunking/rocks.py": 17,
    "subjects/world_7/spelunking/shop.py": 7,
    "subjects/world_7/spelunking/tables.py": 7,
    "subjects/world_7/sushi_station/sushi_station.py": 15,
    "subjects/world_7/the_button/button.py": 4,
    "subjects/world_7/the_clamworks/clamworks.py": 18,
    "subjects/world_7/zenith_market/zenith_market.py": 4,
}


def test_no_subject_departs_further_from_the_shape() -> None:
    found = {path: sum(kinds.values()) for path, kinds in scan().items()}
    over = {path: (count, EXCEPTIONS.get(path, 0), dict(scan()[path])) for path, count in found.items()
            if count > EXCEPTIONS.get(path, 0)}
    assert not over, "write it in the subject shape (.claude/rules/subjects.md; subjects/world_2/arcade/arcade.py)"


def test_a_listed_count_is_not_loose() -> None:
    found = {path: sum(kinds.values()) for path, kinds in scan().items()}
    loose = {path: (listed, found.get(path, 0)) for path, listed in EXCEPTIONS.items() if found.get(path, 0) < listed}
    assert not loose, f"lower or remove these rows: {loose}"


def test_each_departure_is_told_apart() -> None:
    source = '''
import re
class R(Row):
    x: Any
class S(Subject):
    t = Table("_rows", key="k")
    u = Table(View, row=R, key="k")
    def f(self):
        int(needs(load("x"), "y"))
        re.match("a", "b")
        raise FactMissing("z")
'''
    assert departures(source) == {"string rows": 1, "no row model": 1, "Any": 1, "validation": 4,
                                  "cast": 1, "regex": 1}
    assert departures("class R(Row):\n    x: int\n") == {"row model elsewhere": 1}
