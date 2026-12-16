"""What a kill gives each Master Class, monster by monster, and each class roll's drops by world."""

from __future__ import annotations

from idleonwikibot.models._core.types import ItemId
from idleonwikibot.models.enemies.class_drop import (
    ClassDrop,
    ClassRollDrops,
    RolledItem,
    RolledMonster,
    RolledWorld,
)
from idleonwikibot.models.enemies.enemy import Enemy
from idleonwikibot.models.talents.classes.class_drops import ClassDrops, ClassRoll
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.enemies.enemy_repo import EnemyRepo
from idleonwikibot.repos.enemies.enemy_rules_facts import EnemyRulesFacts
from idleonwikibot.repos.enemies.tempest_drops_facts import TempestDropsFacts
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import RandoListRepo
from idleonwikibot.repos.talents.classes.class_drops_facts import ClassDropsFacts
from idleonwikibot.repos.talents.family_bonuses.game_class_repo import GameClassRepo
from idleonwikibot.repos.world_6.royal_armory.royal_parchment_drops_facts import (
    RoyalParchmentDropsFacts,
)

#: What the game names a monster's money drop.
COIN = "COIN"

#: The monsters a kill is had of: ``afkType`` FIGHTING (skill nodes and chests are not killed).
FIGHTING = "FIGHTING"


def coins_of(enemy: Enemy) -> float | None:
    """The monster's coin drop, which the class rolls and the Weakness read: its first drop, where that is coins."""
    table = enemy.drops
    if table is None or not table.drops or table.drops[0].item != COIN:
        return None
    return float(table.drops[0].quantity)


class ClassDropRepo(Repository[ClassDrop]):
    """Each fighting monster's drops for the Master Classes (`ClassDropsFacts`, `TempestDropsFacts`), in the
    game's order, keyed ``<monster>/<n>``; and on the Parchment monster the Royal Guardian's Parchment and every
    other class's (`RoyalParchmentDropsFacts`).

    Every roll needs the monster's first drop to be its coins. A crystal's coins are rewritten to a multiple of
    its spawner's when it appears, so it has only the Novadust, which does not follow the coins.
    """

    place = Place("Enemies", plumbing=True)

    enemies: EnemyRepo
    classes: ClassDropsFacts | None
    tempest: TempestDropsFacts | None
    enemy_rules: EnemyRulesFacts | None
    lists: RandoListRepo
    parchment: RoyalParchmentDropsFacts | None
    game_classes: GameClassRepo

    def build(self) -> None:
        classes = self.classes.row() if self.classes is not None else None
        if classes is None:
            return
        for enemy in self.enemies.as_list:
            if enemy.details is not None and str(enemy.details.afk_type) == FIGHTING:
                self.add_monster(enemy, classes)

    def add_monster(self, enemy: Enemy, classes: ClassDrops) -> None:
        for position, one in enumerate(self.drops_of(enemy, classes), start=1):
            self.add(f"{enemy.internal_name}/{position}", one)

    def drops_of(self, enemy: Enemy, classes: ClassDrops) -> list[ClassDrop]:
        """One monster's class drops, in the order its kill rolls them."""
        tempest = self.tempest.row() if self.tempest is not None else None
        coins = coins_of(enemy)
        if tempest is None or coins is None:
            return []
        key = str(enemy.internal_name)
        rules = self.enemy_rules.row() if self.enemy_rules is not None else None
        place = enemy.map_data
        map_id = int(place.map.id) if place is not None else None
        out: list[ClassDrop] = []

        def add(roll: str, item: str, chance: float, quantity: float | None = None, most: int = 1) -> None:
            out.append(ClassDrop(monster=key, roll=roll, item=item, chance=chance, quantity=quantity, most=most))

        def rolls(roll: ClassRoll) -> bool:
            return roll.gives(key) and (roll.excluded_map is None or map_id != roll.excluded_map)

        if rules is not None and key.startswith(rules.crystal.prefix):
            add("dust", classes.novadust_item, float(tempest.novadust_chance))
            return out
        bones, dust, tachyons = classes.bones, classes.dust, classes.tachyons
        if rolls(bones) and bones.item(coins):
            add("bones", str(bones.item(coins)), float(bones.chance), bones.quantity(coins), bones.most)
        if rolls(dust):
            add("dust", f"{dust.item_prefix}{tempest.dust_type(coins)}", float(dust.chance),
                tempest.dust_quantity(coins), dust.most)
        weapon, ring = tempest.weapon(coins), tempest.ring(coins)
        if weapon is not None:
            add("dust", f"EquipmentBowsTempest{weapon}", float(tempest.weapon_chance))
        if ring is not None:
            add("dust", f"EquipmentRingsTempest{ring}", float(tempest.ring_chance))
        medallions = self.lists.as_list
        listed = medallions[classes.medallion_list].elements if classes.medallion_list < len(medallions) else []
        if key in listed and map_id is not None:
            add("dust", classes.medallion_item, tempest.medallion(map_id))
        add("dust", classes.novadust_item, float(tempest.novadust_chance))
        if rolls(tachyons) and tachyons.item(coins):
            add("tachyons", str(tachyons.item(coins)), float(tachyons.chance), tachyons.quantity(coins), tachyons.most)
        return out + self.parchment_of(key)

    def parchment_of(self, key: str) -> list[ClassDrop]:
        """The Parchment monster's drops by the killer's class: the Royal Guardian's at its chance (before the
        Royal Armory's bonuses), every other class's on every kill."""
        rule = next(iter(self.parchment.as_list), None) if self.parchment is not None else None
        if rule is None or key != rule.monster:
            return []
        royal = next((one for one in self.game_classes.as_list if int(one.index) == rule.royal_class), None)
        if royal is None:
            self.version.problem(f"ClassDropRepo: no class {rule.royal_class}, which the Parchment's rule names")
            return []
        return [ClassDrop(monster=key, roll="parchment", killer_class=str(royal.name), item=rule.item, chance=rule.chance, quantity=1),
                ClassDrop(monster=key, roll="others", item=rule.other_item, chance=1, quantity=rule.other_quantity)]


class ClassRollDropsRepo(Repository[ClassRollDrops]):
    """Each class roll that names its item by the monster's coins (a `ClassRoll` with ``types``: the Death
    Bringer's bones, the Arcane Cultist's tachyons), keyed by its `ClassDrops` field: each fighting monster's
    first drop of it (`ClassDropRepo`), by the world of its map in the game's order, with its HP and coins."""

    place = Place("Enemies", plumbing=True)

    drops: ClassDropRepo
    enemies: EnemyRepo
    classes: ClassDropsFacts | None

    def build(self) -> None:
        classes = self.classes.row() if self.classes is not None else None
        if classes is None:
            return
        for roll, rule in (("bones", classes.bones), ("dust", classes.dust), ("tachyons", classes.tachyons)):
            if rule.types is not None:
                self.add(roll, self.rolled(roll, rule))

    def rolled(self, roll: str, rule: ClassRoll) -> ClassRollDrops:
        """The roll's drops by world, a monster on no map unplaced."""
        first: dict[str, ClassDrop] = {}
        for one in self.drops.as_list:
            if one.roll == roll:
                first.setdefault(one.monster, one)
        worlds: dict[str, list[RolledMonster]] = {}
        unplaced: list[RolledMonster] = []
        for enemy in self.enemies.as_list:
            drop, details, table, place = first.get(str(enemy.internal_name)), enemy.details, enemy.drops, enemy.map_data
            if drop is None or details is None or table is None or not table.drops:
                continue
            monster = RolledMonster(
                id=str(enemy.internal_name), name=enemy.display_name or details.name,
                area=place.map.name if place is not None else None, hp=details.monster_hp_total,
                coins=float(table.drops[0].quantity), item=RolledItem(id=drop.item, name=ItemId(drop.item)),
                quantity=drop.quantity)
            (worlds.setdefault(str(place.world), []) if place is not None else unplaced).append(monster)
        return ClassRollDrops(roll=roll, chance=rule.chance, most=rule.most, unplaced=unplaced,
                              worlds=[RolledWorld(world=world, monsters=held) for world, held in worlds.items()])
