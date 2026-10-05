"""``Module:ZenithMarket/data.json``: the Zenith Market.

`ZenithMarketUpgradeRepo` holds the market's purchases in the game's order: name, the
cost to unlock, the most levels, the bonus per level and the game's text,
marks and all. A `}` in the text is a multiplier: 1 plus the bonus per level
in hundredths, per level. `ZenithMarketCostRepo` prices every level from the
game's rule: ``cost_to_max`` is each level's cost, from none to the most,
summed, and ``cost_formula`` a level's cost at level ``L`` in the calculator
gadget's language, written from the same rule.

The keys the unconverted ``Module:ZenithMarket`` reads (``purchases``) are
published beside the declared table until nothing reads them.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.cost_formula import floored_below, number
from idleonwikibot.core.wiki.part import shown_name
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models.types import GameText
from idleonwikibot.models.world7.zenith_market_cost import ZenithMarketCost
from idleonwikibot.models.world7.zenith_market_upgrade import ZenithMarketUpgrade
from idleonwikibot.repos.world7.zenith_market_cost_repo import ZenithMarketCostRepo
from idleonwikibot.repos.world7.zenith_market_upgrade_repo import ZenithMarketUpgradeRepo


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def cost_formula(rule: ZenithMarketCost, base: float, growth: float) -> str:
    """The cost of the next level at level ``L``: ``rule``'s ``L + base × growth^L``, floored below its line."""
    return floored_below(f"L + {number(base)} * pow({number(growth)}, L)", float(rule.floor_below))


class ZenithMarket(Subject):
    """The Zenith Market's purchases."""

    purchases = Table(
        ZenithMarketUpgradeRepo, key="shown_name", caption="Zenith Market", max_level="max_level",
        columns=[
            col.name("Name", "name"),
            col.text("Bonus (per level)", "description", id="bonus", fill={
                "{": col.per_level(field="bonus_per_level"),
                "}": col.per_level(field="bonus_per_level", scale=0.01, before="(1 + ", after=")"),
            }),
            col.amount("Max Level", "max_level", id="max"),
            col.amount("Cost to unlock", "unlock_cost", id="cost"),
            col.costs("Cost to Max", id="total", formula="cost_formula", max="max_level",
                      today=col.amount(field="cost_to_max")),
        ],
    )

    def shown_name(self, one: ZenithMarketUpgrade) -> str:
        """The purchase's name as the table shows it, which keys its level box and its notes."""
        return shown_name(said(one.name))

    def rule(self) -> ZenithMarketCost | None:
        """The market's pricing rule; None on a build that has none."""
        return self.source.repo(ZenithMarketCostRepo).get("zenith")

    def cost_formula(self, one: ZenithMarketUpgrade) -> str | None:
        found = self.rule()
        return None if found is None else cost_formula(found, float(one.unlock_cost), float(one.cost_exponent))

    def cost_to_max(self, one: ZenithMarketUpgrade) -> float | None:
        found = self.rule()
        return None if found is None else found.to_max(one.unlock_cost, one.cost_exponent, one.max_level)

    def legacy(self) -> dict[str, Any]:
        """The keys ``Module:ZenithMarket`` reads until its table is drawn from ``_tables``."""
        rule = self.rule()
        return {"purchases": [
            {"name": said(one.name), "unlockCost": one.unlock_cost, "maxLevel": one.max_level,
             "perLevel": one.bonus_per_level, "costExponent": one.cost_exponent, "text": said(one.description),
             "costToMax": rule.to_max(one.unlock_cost, one.cost_exponent, one.max_level) if rule else None,
             "costFormula": cost_formula(rule, float(one.unlock_cost), float(one.cost_exponent)) if rule else None}
            for _key, one in self.source.repo(ZenithMarketUpgradeRepo).items()
        ]}
