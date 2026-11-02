"""``Module:Worship/data.json``: Worship's tables.

- **Prayers** (`WorshipPrayerRepo`, `ItemRepo`): each prayer in the game's order, the
  soul it costs (by name) and the wave that unlocks it, its bonus and curse with
  their level-1 values, and its highest level. The game's placeholders are left
  out (the repository keys none of them).
- **Totems** (`WorshipTotemRepo`, `MapNameRepo`): each totem's map, the Worship
  level and charge it needs, and the soul its waves drop (`WorshipScreenFacts`:
  ``Soul`` and the totem's number from 1), and its name (`WorshipTotemRepo`: the
  game's totem list, and an achievement for a totem the list leaves a placeholder).
- **Towers** (`ConstructionBuildingRepo`, `WorshipTowerTraitRepo`): tower ``t``
  is the building the screen names it from and its traits: its description,
  level-up materials and two traits with their values.
- **Ranks and sizes** (`WorshipEnemyRepo`): each rank's and size's health
  multiplier, from the rule; the ranks to the highest skull, the sizes by name.

The keys the unconverted ``Module:Worship`` reads are published beside the
declared tables until nothing reads them.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from idleonwikibot.core.wiki.curves import PerLevel, curve
from idleonwikibot.core.wiki.numbers import figure
from idleonwikibot.core.wiki.part import entries_of, entry_reader
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table, needs
from idleonwikibot.core.wiki.table import PageRow
from idleonwikibot.models._core.types import spaced
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.general.maps.map_name_repo import MapNameRepo
from idleonwikibot.repos.items.item_repo import ItemRepo
from idleonwikibot.repos.world_3.construction.construction_building_repo import (
    ConstructionBuildingRepo,
)
from idleonwikibot.repos.world_3.worship.prayers.worship_prayer_repo import (
    WorshipPrayerRepo,
)
from idleonwikibot.repos.world_3.worship.worship_enemy_repo import (
    WorshipEnemyRepo,
    WorshipScreenFacts,
)
from idleonwikibot.repos.world_3.worship.worship_rules import WorshipRules
from idleonwikibot.repos.world_3.worship.worship_totem_repo import WorshipTotemRepo
from idleonwikibot.repos.world_3.worship.worship_tower_trait_repo import (
    WorshipTowerTraitRepo,
)

#: A level-up material the game leaves empty.
BLANK = "Blank"


def _screen(source: Source) -> Any:
    return needs(source.repo(WorshipRules).only(WorshipScreenFacts), "the worship_enemies code fact")


def _totems(source: Source, soul: Callable[[str], str]) -> list[dict[str, Any]]:
    screen = _screen(source)
    maps = source.repo(MapNameRepo).as_list
    return [
        {
            "area": str(maps[one.map_index].name),
            "name": one.name,
            "level": one.level_requirement,
            "charge": one.charge_cost,
            "soul": soul(f"{screen.soul_prefix}{screen.soul_from + one.index}"),
        }
        for one in source.repo(WorshipTotemRepo).as_list
    ]


def _towers(source: Source) -> list[dict[str, Any]]:
    buildings = source.repo(ConstructionBuildingRepo).as_list
    first = _screen(source).tower_from
    out = []
    for at, trait in enumerate(source.repo(WorshipTowerTraitRepo).as_list):
        tower = buildings[first + at]
        out.append({
            "name": spaced(tower.name),
            "text": spaced(tower.description),
            "materials": [source.item_name(one.item) for one in tower.level_up_req if one.item != BLANK],
            "traits": [
                {"text": spaced(trait.bonus), "value": trait.bonus_value},
                {"text": spaced(trait.upgraded_bonus), "value": trait.upgraded_bonus_value},
            ],
        })
    return out


def _enemies(source: Source, kind: str) -> list[dict[str, Any]]:
    return [
        {"number": one.number, "name": one.name, "health": one.health}
        for one in source.repo(WorshipEnemyRepo).as_list if one.kind == kind
    ]


def _soul(source: Source) -> Callable[[str], str]:
    """A soul's name by its item key."""
    items = source.repo(ItemRepo)

    def soul(key: str) -> str:
        one = items.get(key)
        return spaced(one.display_name) if one is not None else key

    return soul


def _prayers(source: Source) -> list[dict[str, Any]]:
    soul = _soul(source)
    return [
        {
            "name": spaced(one.name),
            "soul": soul(one.soul),
            "wave": one.unlock_wave,
            "bonus": spaced(one.bonus),
            "bonusValue": one.base_quantity,
            "curse": spaced(one.curse),
            "curseValue": one.curse_quantity_per_level,
            "maxLevel": one.max_level,
        }
        for _key, one in source.repo(WorshipPrayerRepo).items()
    ]


def prayer_curve(value: float | None) -> PerLevel | None:
    """A prayer's value at level L, from level 1: its level-1 value times
    max(1, 1 + (L - 1) / 10), the game's rule."""
    return None if value is None else curve("add", per=value / 10, base=value, offset=-1)


def prayer_range(text: str, value: float | None, most: float) -> str | None:
    """From level 1 to the prayer's highest level; none where the text has no value to fill."""
    if "{" not in text or value is None:
        return None
    return f"{figure(value)} - {figure(value * max(1, 1 + (most - 1) / 10))}"


class Worship(Subject):
    """Worship's prayers, totems, towers, and the enemies' ranks and sizes."""

    place = Place("Worship")

    # A prayer is held at level 1 or more: its box starts there.
    prayers = Table("prayer_rows", key="name", files={"prayer_file": "{name}.png"})
    # The game's name for a totem, from its list and achievements; a note's totem= names one it does not.
    totems = Table[PageRow]("totem_rows", key="number",
                   files={"image_file": lambda row: f"{entry_reader(row, 'name')} Totem.gif" if entry_reader(row, "name") else None})
    towers = Table("tower_rows", key="name", files={"image_file": "{name}.png"})
    # A note's name= names a rank.
    ranks = Table("rank_rows", key="number", files={"skull_file": "Status Skull{number}.png"})
    # A note's speed= and notes= fill those columns.
    sizes = Table("size_rows", key="name")

    def prayer_rows(self) -> list[dict[str, Any]]:
        return [
            {"name": one["name"], "anchor": f"Prayers#{one['name']}", "soul": one["soul"], "wave": one["wave"],
             "max_level": one["maxLevel"], "bonus": one["bonus"], "bonus_curve": prayer_curve(one["bonusValue"]),
             "bonus_range": prayer_range(one["bonus"], one["bonusValue"], one["maxLevel"]),
             "curse": one["curse"], "curse_curve": prayer_curve(one["curseValue"]),
             "curse_range": prayer_range(one["curse"], one["curseValue"], one["maxLevel"])}
            for one in _prayers(self.source)
        ]

    def totem_rows(self) -> list[dict[str, Any]]:
        return [one | {"number": at, "default_name": one["name"] or f"Totem {at}"}
                for at, one in enumerate(_totems(self.source, _soul(self.source)), 1)]

    def tower_rows(self) -> list[dict[str, Any]]:
        return _towers(self.source)

    def rank_rows(self) -> list[dict[str, Any]]:
        return [one | {"name": f"Rank {int(one['number'])}", "number": int(one["number"])}
                for one in _enemies(self.source, "rank")]

    def size_rows(self) -> list[dict[str, Any]]:
        return _enemies(self.source, "size")

    def module_keys(self) -> dict[str, Any]:
        """The totems, which ``Module:Worlds`` names by their areas, each with its picture."""
        rows = entries_of(self.declare("totems", Worship.totems)["rows"], "rows")
        files = {entry_reader(row, "number"): entry_reader(row, "image_file") for row in rows}
        return {"totems": [one | ({"file": files[at]} if files.get(at) else {})
                           for at, one in enumerate(_totems(self.source, _soul(self.source)), 1)]}
