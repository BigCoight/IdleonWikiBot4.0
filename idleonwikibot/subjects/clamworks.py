"""``Module:Clamworks/data.json``: the Clamworks' promotions and upgrades.

- **Promotions** (`ClamworksPromotionRepo`): the bonus each promotion level
  gives, the game's text with its `}` the class EXP multiplier
  (`ClamworksClassExpRepo`: each promotion past ``above`` adds ``per`` per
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

The keys the unconverted ``Module:Clamworks`` reads (promotions, classExp,
upgrades) are published beside the declared tables until nothing reads them.
"""

from __future__ import annotations

import math
from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Field
from idleonwikibot.core.wiki.cost_formula import check, number
from idleonwikibot.core.wiki.curves import curve
from idleonwikibot.core.wiki.part import shown_name
from idleonwikibot.core.wiki.subject import PageInput, Subject, Table
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.world7.clamworks_class_exp_repo import ClamworksClassExpRepo
from idleonwikibot.repos.world7.clamworks_promotion_repo import ClamworksPromotionRepo
from idleonwikibot.repos.world7.clamworks_upgrade_repo import ClamworksUpgradeRepo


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


def _class_exp(per: float, above: float, won: int) -> str:
    """The class EXP multiplier with ``won`` promotions, to two decimals as the promotions screen shows it."""
    multi = 1 + max(0.0, per * (won - above)) / 100
    return f"{math.floor(multi * 100 + 0.5) / 100:.10g}"


class Clamworks(Subject):
    """The Clamworks' promotions and upgrades."""

    promotions = Table(
        "promotion_rows", key="level", caption="Bonuses from the Clamworks",
        columns=[
            col.plain("Level", "level"),
            col.text("Effect", "text", id="effect", fill={"}": col.plain(field="class_exp")}),
        ],
    )
    upgrades = Table(
        "upgrade_rows", key="shown_name", caption="Upgrades", page_input=PageInput("promotion", "Promotion"),
        columns=[
            col.name("Upgrade", "name"),
            # An upgrade's bonus is its amount per level times its level (the
            # game's ClamBonuses; MULTI-SCALPING's also times your Multikill over
            # 1,000). } is that bonus as a multiplier; $ is, by upgrade: PEARL
            # VALUE 1 + the bonus; CLAM COMRADES 2 + the level, at most 25; LUCKY
            # DAY and FRUGALITY a discount; PURE PEARLS 50 + the bonus.
            col.text("Effect", "text", id="effect", fill={
                "}": col.choose(by=Field("multi_kind"), kinds={
                    "curve": col.per_level(field="per_level", form="multi", bold=True),
                    "text": col.plain(field="multi_text", bold=True),
                }),
                "$": col.choose(by=Field("dollar_kind"), kinds={
                    "curve": col.per_level(field="dollar_curve", bold=True),
                    "text": col.plain(field="dollar_text", bold=True),
                }),
            }, costs=col.costs(formula="cost_formula", note="At the promotion above; before discounts.")),
        ],
    )

    def promotion_rows(self) -> list[dict[str, Any]]:
        """Each promotion's bonus; past the game's last row, the class EXP multiplier each further one raises."""
        rule = self.source.repo(ClamworksClassExpRepo).get("clamworks")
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

    def shown_name(self, row: dict[str, Any]) -> str:
        """An upgrade's name as its row is keyed: as the table draws it."""
        return shown_name(row["name"])

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:Clamworks`` reads until its tables are drawn from ``_tables``."""
        source = self.source
        rule = source.repo(ClamworksClassExpRepo).get("clamworks")
        return {
            "promotions": [
                {"level": one.index + 1, "text": said(one.bonus)}
                for _key, one in source.repo(ClamworksPromotionRepo).items()
            ],
            "classExp": {"per": rule.per, "above": rule.above} if rule is not None else None,
            "upgrades": [
                {"index": one.index, "name": said(one.name) if one.name else None, "text": said(one.description),
                 "perLevel": one.bonus_per_level, "costFormula": cost_formula(int(one.index), float(one.cost_growth))}
                for _key, one in source.repo(ClamworksUpgradeRepo).items()
            ],
        }
