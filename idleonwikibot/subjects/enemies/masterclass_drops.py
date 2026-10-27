"""``Module:MasterclassDrops/data.json``: what each fighting monster drops for the Death Bringer and the Arcane Cultist.

- **Drops** (`EnemyRepo`, `ItemRepo`, `ClassDropsFacts`): for each class, each
  fighting monster whose kill rolls that class's drop, by world in the game's
  order, with its map and HP and the bone or tachyon its coins give, with the
  base quantity (the game's rules, before the player's own bonuses); and the
  class's chance per kill and the most one kill drops. A fighting monster on no
  map (a boss, a miniboss) is under ``unplaced``, with no area.

``Module:MasterclassDrops`` draws the drops as tiles, one world at a time, the
way ``Module:WindWalker`` draws the Wind Walker's.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.facts.enemy.class_drops import CLASS_DROPS
from idleonwikibot.models._core.types import spaced
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import published
from idleonwikibot.repos.enemies.enemy_repo import EnemyRepo
from idleonwikibot.subjects.enemies.enemy import ARCANE, BONES, class_drops

#: The classes drawn, as the pages name them, with the roll each reads.
CLASSES = {BONES: "bones", ARCANE: "tachyons"}


def _drops(source: Source) -> dict[str, Any]:
    """Each class's roll, and each fighting monster's drop for it, by world."""
    rules = source.repo(published(CLASS_DROPS)).row()
    out: dict[str, Any] = {}
    if rules is None:
        return out
    for kind, roll in CLASSES.items():
        worlds: dict[str, list[dict[str, Any]]] = {}
        unplaced: list[dict[str, Any]] = []
        for enemy in source.repo(EnemyRepo).as_list:
            place, details, table = enemy.map_data, enemy.details, enemy.drops
            if details is None or table is None or not table.drops or details.afk_type != "FIGHTING":
                continue
            drop = next((one for one in class_drops(enemy, source) if one["class"] == kind), None)
            if drop is None:
                continue
            (worlds.setdefault(str(place.world), []) if place is not None else unplaced).append(
                {
                    "id": enemy.internal_name,
                    "name": spaced(enemy.display_name or details.name),
                    "area": spaced(place.map.name) if place is not None else None,
                    "hp": details.monster_hp_total,
                    "coins": float(table.drops[0].quantity),
                    "item": {"id": drop["item"], "name": drop["name"]},
                    "quantity": drop["quantity"],
                }
            )
        chosen = getattr(rules, roll)
        out[kind] = {
            "chance": float(chosen.chance),
            "most": int(chosen.most),
            "worlds": [{"world": world, "monsters": monsters} for world, monsters in worlds.items()],
            "unplaced": unplaced,
        }
    return out


class MasterclassDrops(Subject):
    """The Death Bringer's bones and the Arcane Cultist's tachyons, monster by monster."""

    place = Place("Enemies")

    drops = Table("_no_rows", key="key", notes=False, values="drop_values")

    def _no_rows(self) -> list[dict[str, Any]]:
        return []

    def drop_values(self) -> dict[str, Any]:
        """Each class's drops, which `Module:MasterclassDrops` draws as tiles."""
        return _drops(self.source)
