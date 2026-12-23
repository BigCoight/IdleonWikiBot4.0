"""``Module:Summoning/data.json``: Summoning's upgrades, stones and battles.

- **Upgrades** (`SummoningUpgradeRepo`): each upgrade in its essence colour, in the
  game's order within the colour, with its text, amount per level, cost and
  highest level (``None`` where the game's 9999 stands for no highest level),
  and the cost of a level as a formula on ``L`` (``costFormula``, in the
  calculator gadget's language): the game's ``UpgCost``, ``cost × growth^L``,
  before the player's discounts.
- **Stones** (`SummoningStoneRepo`): each stone's opponents and its boss, as
  battles' ``at``, the boss's base damage and base HP, and the wiki file of its
  essence's icon (``essenceIcon``, the font glyph the screen draws it as;
  ``None`` for a stone with no essence).
- **Battles** (`SummoningBattleRepo`, `MonsterRepo`): every opponent a stone
  fields, by its position in the game's lists (``at``): its name, the monster it fields (by name), the winner bonus a win
  raises and by how much, and its difficulty.
- **Doublers** (``max_levels``, :mod:`core.wiki.max_levels`): every source of the
  Summoning Doublers a player holds, and what each gives.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.cost_formula import geometric
from idleonwikibot.core.wiki.data_page import NOTICE
from idleonwikibot.core.wiki.glyphs import icon_file
from idleonwikibot.core.wiki.max_levels import max_level
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models._core.types import spaced
from idleonwikibot.overrides.constants.world_6.summoning import NO_HIGHEST_LEVEL
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.enemies.monster_repo import MonsterRepo
from idleonwikibot.repos.world_6.summoning.summoning_battle_repo import (
    SummoningBattleRepo,
)
from idleonwikibot.repos.world_6.summoning.summoning_stone_repo import SummoningStoneRepo
from idleonwikibot.repos.world_6.summoning.summoning_upgrade_repo import (
    SummoningUpgradeRepo,
)

#: The Summoning Doublers a player holds, as the bonus flow names the rule.
DOUBLERS = "Holes2.Gambit_SummoningDoublersLeft"

#: The game's highest level for an upgrade that has none.


def _payload(source: Source, version: str) -> dict[str, Any]:
    """Summoning's upgrades, stones and battles."""
    upgrades: list[dict[str, Any]] = [
        {
            "colour": one.colour,
            "name": spaced(one.name),
            "text": spaced(one.bonus),
            "perLevel": one.bonus_quantity,
            "cost": one.cost,
            "costExponent": one.cost_exponent,
            "costFormula": geometric(float(one.cost), float(one.cost_exponent)),
            "maxLevel": None if one.max_level == NO_HIGHEST_LEVEL else one.max_level,
            "discount": one.discount,
        }
        # The ordered view: two colours each have an upgrade named Another Slot.
        for one in source.repo(SummoningUpgradeRepo).as_list
    ]
    stones = source.repo(SummoningStoneRepo).as_list
    fielded = {at for one in stones for at in one.opponents} | {
        one.boss for one in stones if one.boss is not None
    }
    monsters = source.repo(MonsterRepo)
    battles: list[dict[str, Any]] = []
    for one in source.repo(SummoningBattleRepo).as_list:
        if one.index not in fielded:
            continue
        monster = monsters.get(one.enemy_id)
        battles.append(
            {
                "at": one.index,
                "name": spaced(one.name),
                "enemy": spaced(monster.name) if monster is not None else one.enemy_id,
                "bonus": one.win_bonus,
                "bonusQty": one.win_bonus_value,
                "difficulty": one.difficulty,
            }
        )
    return {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "upgrades": upgrades,
        "stones": [
            {
                "stone": one.stone,
                "opponents": one.opponents,
                "boss": one.boss,
                "bossDamage": one.boss_damage,
                "bossHp": one.boss_hp,
                "essenceIcon": icon_file(one.essence_font, one.essence_glyph),
            }
            for one in stones
        ],
        "battles": battles,
    }


class Summoning(Subject):
    """``Module:Summoning/data.json``'s rows as data-only tables, and its other keys as
    the values of ``values``: ``Module:Summoning`` draws them itself."""

    place = Place("Summoning")

    upgrades = Table("_upgrades_rows", key="position", notes=False, caps=(SummoningUpgradeRepo, "name"))
    stones = Table("_stones_rows", key="stone", notes=False)
    battles = Table("_battles_rows", key="name", notes=False)
    max_levels = Table("_no_rows", key="key", notes=False, values="max_level_values")

    built_by = _payload

    def _found(self) -> dict[str, Any]:
        return self._built

    def _upgrades_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["upgrades"])

    def _stones_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["stones"])

    def _battles_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["battles"])

    def _no_rows(self) -> list[dict[str, Any]]:
        return []

    def max_level_values(self) -> dict[str, Any]:
        """Every source of the Summoning Doublers (:mod:`core.wiki.max_levels`)."""
        return {"doublers": max_level(self.source, DOUBLERS)}
