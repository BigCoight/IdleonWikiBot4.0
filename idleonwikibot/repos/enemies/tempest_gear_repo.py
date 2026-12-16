"""Each Tempest weapon and ring with the range of what it drops with, from the drop code and the items."""

from __future__ import annotations

import math
from collections.abc import Callable, Iterable

from idleonwikibot.core.extract.evaluate_values import js_round
from idleonwikibot.facts.enemies.tempest_gear_rolls import TEMPEST_GEAR_ROLLS
from idleonwikibot.models.enemies.tempest_gear import (
    Roll,
    StatRange,
    TempestGear,
    TempestMap,
)
from idleonwikibot.models.items.item_kinds import of_kind
from idleonwikibot.models.items.stat_item import StatItem
from idleonwikibot.models.items.stone_item import StoneItem
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.enemies.enemy_repo import EnemyRepo
from idleonwikibot.repos.enemies.enemy_rules import EnemyRules
from idleonwikibot.repos.enemies.tempest_drops_facts import TempestDropsFacts
from idleonwikibot.repos.items.specific_item_repo import SpecificItemRepo

#: The items the drop code builds, by kind: the name it joins the tier's number to.
GEAR = {"weapon": "EquipmentBowsTempest", "ring": "EquipmentRingsTempest"}
#: The stats a roll and a stone name alike, by the drop's map name, and a stone's own name for the misc.
WEAPON_POWER, MISC_ROLL, MISC_STONE = "Weapon_Power", "UQ1val", "Misc_Bonus"
#: How a stone's first sentence names the item it goes onto: ``Drag onto Tempest Bow to apply``.
ONTO = bot_parameter(("Drag onto ", " to apply"), why="the words around the item kind in an upgrade stone's text")
#: How the monsters a drop is read from are told: they fight, and their first drop is coins.
FIGHTING, COINS = "FIGHTING", "COIN"


def rolled(roll: Roll | None, base: float, maps: StatRange) -> StatRange:
    """A stat's range as it drops: the item's own, plus the roll at its least and most, plus the map's
    part on the least and the most map. No roll keeps the item's own."""
    if roll is None:
        return StatRange(least=base, most=base)
    scale = math.pow(roll.top, roll.power)

    def part(draw: float, at: float) -> float:
        return js_round(draw * scale + roll.times * math.floor(at / roll.per))

    return StatRange(least=base + part(roll.low, maps.least), most=base + part(roll.high, maps.most))


class TempestGearRepo(Repository[TempestGear]):
    """One row per Tempest weapon and ring a fighting monster drops, keyed by the item: the maps its
    monsters stand on, each stat's range there (the item's own, the drop's roll and the map's part),
    and the same with every upgrade slot filled with its stone that adds most."""

    place = Place("Enemies")
    enemies: EnemyRepo
    enemy_rules: EnemyRules
    equipment: SpecificItemRepo

    def build(self) -> None:
        rolls, tempest = self.fact(TEMPEST_GEAR_ROLLS), self.enemy_rules.only(TempestDropsFacts)
        if rolls is None or tempest is None:
            return
        stones = of_kind(self.equipment.as_list, StoneItem)
        for kind, drops, kind_rolls in (("weapon", tempest.weapon, rolls.weapons), ("ring", tempest.ring, rolls.rings)):
            for tier, maps in sorted(self._maps(drops).items()):
                for item in of_kind([self.equipment.get(f"{GEAR[kind]}{tier}")], StatItem):
                    self._add(kind, item, maps, kind_rolls, stones)

    def _maps(self, drops: Callable[[float], int | None]) -> dict[int, list[TempestMap]]:
        """Each tier's maps, in map order, over the fighting monsters that drop it."""
        found: dict[int, dict[float, TempestMap]] = {}
        for enemy in self.enemies.as_list:
            details, table, place = enemy.details, enemy.drops, enemy.map_data
            if details is None or table is None or place is None or not table.drops or details.afk_type != FIGHTING:
                continue
            if table.drops[0].item == COINS and (tier := drops(float(table.drops[0].quantity))) is not None:
                number = float(place.map.id)
                found.setdefault(tier, {})[number] = TempestMap(number=number, name=place.map.name, world=place.world)
        return {tier: [at[number] for number in sorted(at)] for tier, at in found.items()}

    def _add(self, kind: str, item: StatItem, on_maps: list[TempestMap], made: list[Roll],
             stones: Iterable[StoneItem]) -> None:
        rolls = {one.stat: one for one in made}
        fitting = [one for one in stones if str(item.display_name).startswith(_onto(one))]
        if not fitting:
            self.version.problem(f"TempestGearRepo: no upgrade stone goes onto {item.internal_name}")
            return
        stone = max(fitting, key=adds)
        maps = StatRange(least=on_maps[0].number, most=on_maps[-1].number)
        slots = int(item.upgrade_slots_left)
        power = rolled(rolls.get(WEAPON_POWER), float(item.weapon_power), maps)
        misc = rolled(rolls.get(MISC_ROLL), float(item.misc_1_value), maps)

        def filled(found: StatRange, stat: str) -> StatRange:
            gain = slots * stone.effects.get(stat, 0.0)
            return StatRange(least=found.least + gain, most=found.most + gain)

        key = item.internal_name
        self.add(key, TempestGear(
            item=key, name=item.display_name, kind=kind, misc=item.misc_1, maps=maps, slots=slots,
            weapon_power=power, misc_bonus=misc, stone=stone.internal_name,
            stoned_weapon_power=filled(power, WEAPON_POWER), stoned_misc_bonus=filled(misc, MISC_STONE),
            power_roll=rolls.get(WEAPON_POWER), misc_roll=rolls.get(MISC_ROLL),
            base_power=float(item.weapon_power), base_misc=float(item.misc_1_value), stone_name=stone.display_name,
            stone_power=stone.effects.get(WEAPON_POWER, 0.0), stone_misc=stone.effects.get(MISC_STONE, 0.0),
            on_maps=on_maps,
        ))


def adds(stone: StoneItem) -> float:
    """All a stone adds, every stat together: the stone that adds most is the one a full item takes."""
    return sum(stone.effects.values())


def _onto(stone: StoneItem) -> str:
    """The item kind a stone's first sentence drags it onto, or a name no item starts with."""
    first = str(stone.description).partition(".")[0]
    before, after = ONTO
    return first.removeprefix(before).removesuffix(after) if first.startswith(before) and first.endswith(after) else "\0"
