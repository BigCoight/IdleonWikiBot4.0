"""``Module:Clamworks/data.json``: the Clamworks' promotions and upgrades.

- **Promotions** (`ClamworksPromotionRepo`): the bonus each promotion level
  gives, the game's text with its `}` the class EXP multiplier
  (`ClamworksClassExpFacts`: each promotion past ``above`` adds ``per`` per
  cent); past the game's nine rows, to promotion 15, the multiplier each
  further promotion raises.
- **Upgrades** (`ClamworksUpgradeRepo`): the name the screen draws, the game's
  text with its `}` and `$` filled as the Clamworks screen fills them, and the
  cost of a level as a formula on ``L`` and the player's ``promotion`` (the
  number box above the table) in the calculator gadget's language: the game's
  ``Clam_Cost`` before the Clamworks' own discounts, ``growth^L + 3L + L^2.5``
  for the first upgrade and ``Clam_PearlUpgReq ÷ 5 × growth^L + 2L + L^1.5``
  for the rest, where ``Clam_PearlUpgReq`` is ``20 × (10 + 3 ×
  promotion)^(position − 1)``.
"""

from __future__ import annotations

import math
from typing import Any

from idleonwikibot.core.wiki.cost_formula import check, number
from idleonwikibot.core.wiki.curves import curve
from idleonwikibot.core.wiki.part import shown_name
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.facts.world7.clamworks_class_exp import CLAMWORKS_CLASS_EXP
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.enemy.monster_repo import MonsterRepo
from idleonwikibot.repos.published import published
from idleonwikibot.repos.world7.clamworks_promotion_repo import ClamworksPromotionRepo
from idleonwikibot.repos.world7.clamworks_scurge_upgrade_repo import (
    ClamworksScurgeUpgradeRepo,
)
from idleonwikibot.repos.world7.clamworks_upgrade_repo import ClamworksUpgradeRepo
from idleonwikibot.repos.world7.menagerie_unlock_repo import MenagerieUnlockRepo


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def cost_formula(position: int, growth: float) -> str:
    """The cost of the upgrade at ``position``'s next level at level ``L``: ``Clam_Cost``."""
    if position == 0:
        return check(f"pow({number(growth)}, L) + 3 * L + pow(L, 2.5)")
    return check(f"4 * pow(10 + 3 * promotion, {number(position - 1)}) * pow({number(growth)}, L)"
                 " + 2 * L + pow(L, 1.5)")


#: The promotions the table draws: past the game's rows, each further promotion
#: raises the last row's class EXP multiplier.
PROMOTIONS = 15

#: CLAM COMRADES' ``$``: 2 + its level, at most 25, which no curve kind writes.
COMRADES = "{2 + 1 per level, at most 25}"

#: MULTI-SCALPING: its bonus also grows with Multikill, which no curve kind writes.
MULTI_SCALPING = 3


#: The monster whose kills give Scurge EXP: ``"w7a6" == MonsterType && ScurgeUnlocked``.
SCURGE_MONSTER = "w7a6"

#: The Scurgeworks upgrades whose ``$`` is a function of their own level alone, by place on the
#: page, as the screen fills them (``Thingies``' text fill): SELF AFFLICTION's ``100^level`` DMG
#: cut, COST DISSOLVING's ``100 × (1 − 1 ÷ (1 + 25 × level ÷ 100))`` per cent and GRAVESTART's
#: ``ScurgeStartingEXP``, ``0.75 × level ÷ (level + 25)`` of a level's EXP. The rest's ``$`` reads
#: other upgrades or the players on the map and stays unfilled. A test runs each against the game's rule.
SELF_AFFLICTION, COST_DISSOLVING, GRAVESTART = 2, 3, 6
DMG_CUT_BASE = 100
START_EXP = (75, 25)


def _class_exp(per: float, above: float, won: int) -> str:
    """The class EXP multiplier with ``won`` promotions, to two decimals as the promotions screen shows it."""
    multi = 1 + max(0.0, per * (won - above)) / 100
    return f"{math.floor(multi * 100 + 0.5) / 100:.10g}"


class Clamworks(Subject):
    """The Clamworks' promotions and upgrades."""

    promotions = Table("promotion_rows", key="level")
    upgrades = Table("upgrade_rows", key="shown_name")
    # The Scurgeworks, the second page of upgrades (1.23): bought with Scurge points.
    scurge = Table("scurge_rows", key="shown_name", values="scurge_values")

    def promotion_rows(self) -> list[dict[str, Any]]:
        """Each promotion's bonus; past the game's last row, the class EXP multiplier each further one raises."""
        rule = self.source.repo(published(CLAMWORKS_CLASS_EXP)).row()
        rows: list[dict[str, Any]] = [
            {"level": one.index + 1, "text": said(one.bonus)}
            for _key, one in self.source.repo(ClamworksPromotionRepo).items()
        ]
        if rule is None:
            return [one | {"class_exp": None} for one in rows]
        per, above = float(rule.per), float(rule.above)
        if rows and "}" in rows[-1]["text"]:
            last = rows[-1]["text"]
            rows += [{"level": level, "text": last} for level in range(rows[-1]["level"] + 1, PROMOTIONS + 1)]
        return [one | {"class_exp": _class_exp(per, above, one["level"])} for one in rows]

    def upgrade_rows(self) -> list[dict[str, Any]]:
        """Each upgrade with its marks as the Clamworks screen fills them."""
        out = []
        for _key, one in self.source.repo(ClamworksUpgradeRepo).items():
            at, amount = int(one.index), float(one.bonus_per_level or 0)
            dollars: dict[int, dict[str, Any] | str] = {
                0: curve("add", per=amount, base=1),
                1: COMRADES,
                2: curve("cheaper", per=amount),
                4: curve("cheaper", per=amount),
                5: curve("add", per=amount, base=50),
            }
            dollar = dollars.get(at)
            multikill = at == MULTI_SCALPING
            out.append({
                "name": said(one.name) if one.name else "", "text": said(one.description),
                "per_level": curve("add", per=amount),
                "multi_kind": "text" if multikill else "curve",
                "multi_text": f"{{1 + {amount:.10g} × level × Multikill ÷ 1,000 ÷ 100}}" if multikill else None,
                "dollar_kind": None if multikill or dollar is None else "text" if isinstance(dollar, str) else "curve",
                "dollar_curve": dollar if isinstance(dollar, dict) and not multikill else None,
                "dollar_text": dollar if isinstance(dollar, str) else None,
                "cost_formula": cost_formula(at, float(one.cost_growth)),
            })
        return out

    def scurge_rows(self) -> list[dict[str, Any]]:
        """Each Scurgeworks upgrade: ``}`` is one plus its bonus per level in hundredths, ``$`` as
        :data:`SELF_AFFLICTION` and the others fill it, a Scurge point's cost and the Scurge level it opens at."""
        out = []
        for _key, one in self.source.repo(ClamworksScurgeUpgradeRepo).items():
            at, amount = int(one.index), float(one.bonus_per_level)
            dollars: dict[int, dict[str, Any]] = {
                SELF_AFFLICTION: curve("power", per=DMG_CUT_BASE),
                COST_DISSOLVING: curve("cheaper", per=amount),
                GRAVESTART: curve("decay", x1=START_EXP[0], x2=START_EXP[1]),
            }
            out.append({
                "name": said(one.name) if one.name else "", "text": said(one.description),
                "per_level": curve("add", per=amount), "dollar_curve": dollars.get(at),
                "level_required": int(one.level_required), "cost": float(one.cost),
                "cost_formula": check(number(float(one.cost))),
            })
        return out

    def scurge_values(self) -> dict[str, Any]:
        """The Scurge level's EXP rule as a formula of the level, the unlock that opens the page
        and the monster whose kills give Scurge EXP."""
        unlocks = self.source.repo(MenagerieUnlockRepo)
        formula, unlock = unlocks.scurge_exp_formula(), unlocks.scurge_unlock()
        monster = self.source.repo(MonsterRepo).by_key.get(SCURGE_MONSTER)
        if formula is None or unlock is None:
            return {}
        return {
            "exp_formula": formula, "unlock_text": said(unlock.text), "unlock_rank": unlock.rank,
            "monster": said(monster.name) if monster is not None else None,
        }

    def shown_name(self, row: dict[str, Any]) -> str:
        """An upgrade's name as its row is keyed: as the table draws it."""
        return shown_name(row["name"])
