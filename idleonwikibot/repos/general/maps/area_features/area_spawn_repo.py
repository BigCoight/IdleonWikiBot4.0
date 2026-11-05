"""AreaSpawnRepo: the fishing spots and fighting monsters each area's own code spawns."""

from __future__ import annotations

from idleonwikibot.models._core.types import shipped
from idleonwikibot.models.enemies.monster import Monster
from idleonwikibot.models.general.maps.area_feature import AreaFeature, FeatureKind
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.enemies.monster_repo import MonsterRepo
from idleonwikibot.repos.general.maps.map_repo import MapRepo
from idleonwikibot.repos.general.maps.scene_monster_repo import SceneMonsterRepo
from idleonwikibot.repos.general.skills.skilling_node_repo import SkillingNodeRepo
from idleonwikibot.repos.world_3.trapping.trapping_critter_repo import TrappingCritterRepo

#: A monster id the code spawns that is a boss fight's part, not a monster of its own.
BOSS_PART = "BossPart"
#: The name the game gives a monster that is a placeholder.
PLACEHOLDER = "Error"
#: The game's mark for a miniboss, `MonsterDefinitions`' ``SpecialType``.
MINIBOSS = "a"
#: The AFK type of a monster that fights.
FIGHTING = "FIGHTING"
#: The AFK type of a fishing spot.
FISHING = "FISHING"


def _fighting(monster: Monster) -> FeatureKind | None:
    """A fighting monster's kind: a ``miniboss`` where the game marks it one, an ``enemy`` where it moves."""
    if str(monster.name) == PLACEHOLDER or monster.afk_type != FIGHTING:
        return None
    return "miniboss" if monster.special_type == MINIBOSS else "enemy" if monster.move_speed else None


class AreaSpawnRepo(Repository[AreaFeature]):
    """Each monster an area's own code spawns (`SceneMonsterRepo`), in the code's order: a fishing
    spot as an ``enemy``, like a fishing map's own; a monster that fights as a ``miniboss`` where the
    game marks it one (``SpecialType`` ``a``), an ``enemy`` where it moves, once per area by name.

    Left out: the map's own enemy, a monster that is some map's enemy, skilling nodes, critters, a
    boss's part, a monster that stands still (a nest, a rune), and one named ``Error``.
    """

    place = Place("Maps", plumbing=True)

    maps: MapRepo
    scenes: SceneMonsterRepo
    monsters: MonsterRepo
    nodes: SkillingNodeRepo
    critters: TrappingCritterRepo

    def build(self) -> None:
        maps = self.maps.as_list
        skip = ({one.enemy for one in maps if one.enemy} | {node.id for node in self.nodes.as_list}
                | {one.internal_name for one in self.critters.as_list} | {BOSS_PART})
        for one in self.scenes.as_list:
            monster = self.monsters.get(one.monster)
            place = maps[one.map] if 0 <= one.map < len(maps) else None
            if monster is None or place is None or not place.area or one.monster == place.enemy:
                continue
            fishing = monster.afk_type == FISHING
            kind: FeatureKind | None = "enemy" if fishing else None if one.monster in skip else _fighting(monster)
            row = AreaFeature.on(place, kind, shipped(monster.name), id=monster.internal_name) if kind is not None else None
            if row is not None and row.key not in self.by_key and (fishing or not self._named(row)):
                self.add(row.key, row)

    def _named(self, row: AreaFeature) -> bool:
        """Whether a spawned row of the area already has ``row``'s name."""
        return any(one.map == row.map and one.name == row.name for one in self.as_list)
