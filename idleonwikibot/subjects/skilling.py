"""``Module:Skilling/data.json``: World 1 and 2's skilling tables.

- **Nodes** (`SkillingNodeRepo`), per skill page (Mining, Choppin, Catching,
  Spelunking):
  each node's game name, the item it yields (the item with the node's own id),
  the least efficiency for a first chance, for every hit and for two, three and
  four items a hit, from the game's ``ChanceToHarvest`` and ``OreValue`` rules
  with no other bonus; its EXP and the maps whose characters work it.
- **Fish** (`FishingPoolRepo`): each pool's fish by depth (the pool's slot,
  from 0), the efficiency it needs, its EXP and its attack.
- **Anvil points** (`AnvilPointCostFacts`): each step's drop, the points it
  buys and the drops they cost together, with no bubble's reduction.
- **The forge** (`ForgeOreRepo`, `ForgeOilRepo`): each ore's bar, ores a bar
  and seconds a bar in the first slot; each oil's effect, boost and the
  chance a bar uses it up.
"""

from __future__ import annotations

import functools
from typing import Any

from idleonwikibot.core.wiki.data_page import NOTICE
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.repos.enemy.monster_repo import MonsterRepo
from idleonwikibot.repos.world1.anvil_point_cost_facts import AnvilPointCostFacts
from idleonwikibot.repos.world1.forge_material_repo import ForgeOilRepo, ForgeOreRepo
from idleonwikibot.repos.world1.skilling_node_repo import SkillingNodeRepo
from idleonwikibot.repos.world2.fishing_pool_repo import FishingPoolRepo

#: Each node skill's ``afkType``, by the page its table is on.
PAGES = {"MINING": "Mining", "CHOPPIN": "Choppin", "CATCHING": "Catching", "SPELUNKING": "Spelunking"}


def _nodes(source: Source) -> dict[str, list[dict[str, Any]]]:
    out: dict[str, list[dict[str, Any]]] = {page: [] for page in PAGES.values()}
    for one in source.repo(SkillingNodeRepo).as_list:
        two, three, four = one.more_items
        out[PAGES[one.skill]].append({
            "id": one.id, "name": one.name, "product": source.item_name(one.id),
            "firstChance": one.first_chance, "everyHit": one.every_hit,
            "twoItems": two, "threeItems": three, "fourItems": four,
            "exp": one.exp, "areas": one.areas,
        })
    return out


def _fish(source: Source) -> list[dict[str, Any]]:
    monsters = source.repo(MonsterRepo)
    out = []
    for one in source.repo(FishingPoolRepo).as_list:
        pool = monsters.get(str(one.pool))
        out.append({
            "pool": str(pool.name).replace("_", " ") if pool is not None else str(one.pool),
            "fish": source.item_name(str(one.fish)), "depth": one.slot,
            "efficiency": one.efficiency_required, "exp": one.exp_given, "attack": one.damage_dealt,
        })
    return out


def _anvil_points(source: Source) -> list[dict[str, Any]]:
    return [
        {"from": one.bought_from + 1, "to": one.last_point, "item": source.item_name(str(one.item)), "total": one.total}
        for one in source.repo(AnvilPointCostFacts).as_list
    ]


def _forge(source: Source) -> dict[str, list[dict[str, Any]]]:
    return {
        "ores": [
            {"ore": source.item_name(one.item), "bar": source.item_name(one.bar),
             "ores": one.ores_per_bar, "seconds": one.seconds_per_bar}
            for one in source.repo(ForgeOreRepo).as_list
        ],
        "oils": [
            {"oil": source.item_name(one.item), "effect": one.effect, "boost": one.boost, "consumed": one.consumed}
            for one in source.repo(ForgeOilRepo).as_list
        ],
    }


def _payload(source: Source, version: str) -> dict[str, Any]:
    """The node, fish, anvil point and forge tables of World 1 and 2's skills."""
    return {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "nodes": _nodes(source),
        "fish": _fish(source),
        "anvilPoints": _anvil_points(source),
        "forge": _forge(source),
    }


class Skilling(Subject):
    """``Module:Skilling/data.json``'s rows as data-only tables, and its other keys as
    the values of ``values``: ``Module:Skilling`` draws them itself."""

    fish = Table("_fish_rows", key="position", notes=False)
    anvilPoints = Table("_anvilPoints_rows", key="item", notes=False)  # noqa: N815 - the module's name for the table
    values = Table("_no_rows", key="key", notes=False, values="_page_values")

    @functools.cached_property
    def _built(self) -> dict[str, Any]:
        found = _payload(self.source, self.version)
        found.pop("_generated", None)
        return found

    def _found(self) -> dict[str, Any]:
        return self._built

    def _fish_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["fish"])

    def _anvilPoints_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["anvilPoints"])

    def _no_rows(self) -> list[dict[str, Any]]:
        return []

    def _page_values(self) -> dict[str, Any]:
        found = self._found()
        return {name: found[name] for name in ("nodes", "forge")}

    def module_keys(self) -> dict[str, Any]:
        """The keys the module drew from before it read the tables, kept until
        the module reading the tables is live."""
        return dict(self._found())
