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
  ``Clam_Cost`` with every discount it reads at none and ``Clam_PearlUpgReq``
  written in (`clamworks_cost_rules`). An upgrade whose bonus also reads the
  player's Multikill (``ClamBonuses``, `clam_value_rules`) writes its ``}`` as
  that rule.
"""

from __future__ import annotations

import math
import re
from typing import Any

from idleonwikibot.core.wiki.cost_formula import check, folded, number
from idleonwikibot.core.wiki.curves import PerLevel, curve, fitted_curve
from idleonwikibot.core.wiki.effect_notes import fill_note
from idleonwikibot.core.wiki.numbers import figure
from idleonwikibot.core.wiki.part import shown_name
from idleonwikibot.core.wiki.subject import Subject, Table, needs
from idleonwikibot.facts._core.rules import GameRule
from idleonwikibot.facts.world_7.the_clamworks.clam_value_rules import CLAM_VALUE_RULES
from idleonwikibot.facts.world_7.the_clamworks.clamworks_cost_rules import CLAMWORKS_COST
from idleonwikibot.models._core.types import spaced
from idleonwikibot.models.world_7.the_clamworks.clamworks_fill import ClamworksFill
from idleonwikibot.overrides.constants import wiki_choice
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_text import level_formula
from idleonwikibot.repos.enemies.monster_repo import MonsterRepo
from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_unlock_repo import (
    MenagerieUnlockRepo,
)
from idleonwikibot.repos.world_7.the_clamworks.clamworks_class_exp_facts import (
    ClamworksClassExpFacts,
)
from idleonwikibot.repos.world_7.the_clamworks.clamworks_fill_repo import (
    ClamworksFillRepo,
)
from idleonwikibot.repos.world_7.the_clamworks.clamworks_promotion_repo import (
    ClamworksPromotionRepo,
)
from idleonwikibot.repos.world_7.the_clamworks.clamworks_scurge_upgrade import (
    ClamworksScurgeUpgrade,
)
from idleonwikibot.repos.world_7.the_clamworks.clamworks_upgrade import ClamworksUpgrade
from idleonwikibot.repos.world_7.the_clamworks.clamworks_upgrade_repo import (
    GROWTH,
    PER_LEVEL,
)
from idleonwikibot.repos.world_7.the_clamworks.scurge_kill_facts import ScurgeKillFacts

#: The save slots the rules read: the promotion reached, and the Pearl upgrade at ``t``'s level at ``LEVELS + t``.
PROMOTION, LEVELS = "OptionsListAccount[464]", 455
#: The term the Pearl upgrades' bonus reads the player's Multikill by.
MULTIKILL = 'WorkbenchStuff("MultiKillTOTAL",0,0)'


def cost_formula(rules: dict[str, GameRule], position: int, growth: float) -> str:
    """``Clam_Cost`` for the Pearl upgrade at ``position`` as a formula of its level ``L`` and ``promotion``.

    Every discount the rule reads is at none; ``Clam_PearlUpgReq`` is written in.
    """
    cost, request = rules["Clam_Cost"], rules["Clam_PearlUpgReq"]
    asked = level_formula(request.expression, {PROMOTION: "promotion"}, request.inputs, (position, 0))
    terms: dict[str, str | float] = {
        f"OptionsListAccount[{LEVELS + position}]": "L", PROMOTION: "promotion",
        f"CustomLists.h.Spelunky[{GROWTH}][{position}]": growth, 'Thingies("Clam_PearlUpgReq",t,0)': f"({asked})",
    }
    return check(folded(level_formula(cost.expression, terms, cost.inputs, (position, 0), others=0)))


def multikill_text(rules: dict[str, GameRule], position: int, amount: float) -> str | None:
    """The Pearl upgrade at ``position``'s ``}`` as ``ClamBonuses`` writes it, where it reads Multikill; else None."""
    bonus = rules["ClamBonuses"]
    terms: dict[str, str | float] = {
        f"OptionsListAccount[{LEVELS + position}]": "level", MULTIKILL: "Multikill",
        f"CustomLists.h.Spelunky[{PER_LEVEL}][{position}]": amount,
    }
    formula = folded(level_formula(bonus.expression, terms, bonus.inputs, (position, 0), others=0))
    if "Multikill" not in formula:
        return None
    shown = formula.replace(" * ", " × ").replace(" / ", " ÷ ").replace("1000", "1,000")
    return f"{{1 + {shown} ÷ 100}}"


#: The promotions the table draws: past the game's rows, each further promotion
#: raises the last row's class EXP multiplier.
PROMOTIONS = wiki_choice(15, why="how many promotions the wiki's table draws past the game's rows")



def _shown(fill: ClamworksFill) -> PerLevel | str | None:
    """A fill as the row draws it: its curve, or its rule as a formula of the level; None where it reads the save."""
    if fill.curve is not None:
        return fitted_curve(fill.curve)
    return "{" + re.sub(r"\bL\b", "level", fill.formula) + "}" if fill.formula else None


def _class_exp(per: float, above: float, won: int) -> str:
    """The class EXP multiplier with ``won`` promotions, to two decimals as the promotions screen shows it."""
    multi = 1 + max(0.0, per * (won - above)) / 100
    return f"{figure(math.floor(multi * 100 + 0.5) / 100)}"


class Clamworks(Subject):
    """The Clamworks' promotions and upgrades."""

    place = Place("The Clamworks")

    promotions = Table("promotion_rows", key="level")
    upgrades = Table("upgrade_rows", key="shown_name")
    # The Scurgeworks, the second page of upgrades (1.23): bought with Scurge points.
    scurge = Table("scurge_rows", key="shown_name", values="scurge_values")

    def promotion_rows(self) -> list[dict[str, Any]]:
        """Each promotion's bonus; past the game's last row, the class EXP multiplier each further one raises."""
        rule = self.source.repo(ClamworksClassExpFacts).row()
        rows: list[dict[str, Any]] = [
            {"level": one.index + 1, "text": spaced(one.bonus)}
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
        upgrades = self.source.repo(ClamworksUpgrade)
        costs, values = upgrades.rules(CLAMWORKS_COST), upgrades.rules(CLAM_VALUE_RULES)
        costs, values = needs(costs, "the Clamworks cost rules"), needs(values, "the Clamworks value rules")
        for _key, one in upgrades.items():
            at, amount = int(one.index), float(one.bonus_per_level or 0)
            fill = upgrades.part(one, ClamworksFillRepo)
            dollar: PerLevel | str | None = None
            if fill is not None:
                dollar = _shown(fill)
            multi_text = multikill_text(values, at, amount)
            multikill = multi_text is not None
            out.append({
                "name": spaced(one.name) if one.name else "", "text": spaced(one.description),
                "per_level": curve("add", per=amount),
                "multi_kind": "text" if multikill else "curve",
                "multi_text": multi_text,
                "dollar_kind": None if multikill or dollar is None else "text" if isinstance(dollar, str) else "curve",
                "dollar_curve": dollar if isinstance(dollar, PerLevel) and not multikill else None,
                "dollar_text": dollar if isinstance(dollar, str) else None,
                "cost_formula": cost_formula(costs, at, float(one.cost_growth)),
            })
        return out

    def scurge_rows(self) -> list[dict[str, Any]]:
        """Each Scurgeworks upgrade: ``}`` is one plus its bonus per level in hundredths, ``$`` as
        :data:`SELF_AFFLICTION` and the others fill it, a Scurge point's cost and the Scurge level it opens at."""
        out = []
        scurge = self.source.repo(ClamworksScurgeUpgrade)
        for _key, one in scurge.items():
            amount = float(one.bonus_per_level)
            fill = scurge.part(one, ClamworksFillRepo)
            dollar = _shown(fill) if fill is not None else None
            note = fill_note(fill.shows) if fill is not None else None
            out.append({
                **({"dollar_note": note} if note else {}),
                "name": spaced(one.name) if one.name else "", "text": spaced(one.description),
                "per_level": curve("add", per=amount),
                "dollar_curve": dollar if isinstance(dollar, PerLevel) else None,
                "dollar_text": dollar if isinstance(dollar, str) else None,
                "level_required": int(one.level_required), "cost": float(one.cost),
                "cost_formula": check(number(float(one.cost))),
            })
        return out

    def scurge_values(self) -> dict[str, Any]:
        """The Scurge level's EXP rule as a formula of the level, the unlock that opens the page
        and the monster whose kills give Scurge EXP."""
        unlocks = self.source.repo(MenagerieUnlockRepo)
        formula, unlock = unlocks.scurge_exp_formula(), unlocks.scurge_unlock()
        kill = self.source.repo(ScurgeKillFacts).row()
        monster = self.source.repo(MonsterRepo).by_key.get(kill.monster) if kill is not None else None
        if formula is None or unlock is None:
            return {}
        return {
            "exp_formula": formula, "unlock_text": spaced(unlock.text), "unlock_rank": unlock.rank,
            "monster": spaced(monster.name) if monster is not None else None,
        }

    def shown_name(self, row: dict[str, Any]) -> str:
        """An upgrade's name as its row is keyed: as the table draws it."""
        return shown_name(row["name"])
