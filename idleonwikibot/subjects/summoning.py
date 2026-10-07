"""``Module:Summoning/data.json``: Summoning's upgrades, stones and battles.

- **Upgrades** (`SummoningUpgradeRepo`): each upgrade in its essence colour, in the
  game's order within the colour, with its text, amount per level, cost and
  highest level (``None`` where the game's 9999 stands for no highest level),
  and the cost of a level as a formula on ``L`` (``costFormula``, in the
  calculator gadget's language): the game's ``UpgCost``, ``cost × growth^L``,
  before the player's discounts.
- **Stones** (`SummoningStoneRepo`): each stone's opponents and its boss, as
  battles' ``at``, and the boss's base damage and base HP.
- **Battles** (`SummoningBattleRepo`, `MonsterRepo`): every opponent a stone
  fields, by its position in the game's lists (``at``): its name, the monster it fields (by name), the winner bonus a win
  raises and by how much, and its difficulty.
"""

from __future__ import annotations

import functools
from typing import Any

from idleonwikibot.core.wiki.cost_formula import geometric
from idleonwikibot.core.wiki.data_page import NOTICE
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.enemy.monster_repo import MonsterRepo
from idleonwikibot.repos.world6.summoning_battle_repo import SummoningBattleRepo
from idleonwikibot.repos.world6.summoning_stone_repo import SummoningStoneRepo
from idleonwikibot.repos.world6.summoning_upgrade_repo import SummoningUpgradeRepo

#: The game's highest level for an upgrade that has none.
NO_HIGHEST_LEVEL = 9999


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def _payload(source: Source, version: str) -> dict[str, Any]:
    """Summoning's upgrades, stones and battles."""
    upgrades: list[dict[str, Any]] = [
        {
            "colour": one.colour,
            "name": said(one.name),
            "text": said(one.bonus),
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
                "name": said(one.name),
                "enemy": said(monster.name) if monster is not None else one.enemy_id,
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
            }
            for one in stones
        ],
        "battles": battles,
    }


class Summoning(Subject):
    """``Module:Summoning/data.json``'s rows as data-only tables, and its other keys as
    the values of ``values``: ``Module:Summoning`` draws them itself."""

    upgrades = Table("_upgrades_rows", key="position", notes=False)
    stones = Table("_stones_rows", key="stone", notes=False)
    battles = Table("_battles_rows", key="name", notes=False)

    @functools.cached_property
    def _built(self) -> dict[str, Any]:
        found = _payload(self.source, self.version)
        found.pop("_generated", None)
        return found

    def _found(self) -> dict[str, Any]:
        return self._built

    def _upgrades_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["upgrades"])

    def _stones_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["stones"])

    def _battles_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["battles"])

    def module_keys(self) -> dict[str, Any]:
        """The keys the module drew from before it read the tables, kept until
        the module reading the tables is live."""
        return dict(self._found())
