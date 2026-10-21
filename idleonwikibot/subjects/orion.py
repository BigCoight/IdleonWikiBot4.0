"""``Module:Orion/data.json``: Orion's feather upgrades, his bonuses and his Megafeathers.

- **Upgrades** (`OrionUpgradeRepo`): the nine upgrades in the order the game
  lists them, each with its picture, the feathers it needs to unlock, the
  game's text with the screen's own fills (`}` per level, `@` a discount per
  level, `{` the restart multiplier), and the cost of a level as a formula on
  ``L`` in the calculator gadget's language: the game's ``OwlCost`` before the
  player's discounts, ``cost × growth^L``, and for the first upgrade ``cost ×
  L × max(1.05, growth)^L``.
- **Bonuses** (`OrionBonusRepo`): the bonuses the Bonuses upgrade grants in
  turn, each with its amount per turn.
- **Megafeathers** (`MegaRewardFacts`): what the final reset gives, the last
  with what its `{` is when first given.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.rule_formula import CostRead
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.facts.world7.orion_fills import ORION_FILLS
from idleonwikibot.facts.world7.table_rules import SUMMONING_COSTS
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.published import published
from idleonwikibot.repos.world7.mega_reward_facts import MegaRewardFacts
from idleonwikibot.repos.world7.orion_bonus_repo import OrionBonusRepo
from idleonwikibot.repos.world7.orion_upgrade_repo import OrionUpgradeRepo

#: ``OwlCost``, read with an upgrade's level (``OptionsListAccount[254 + t]``) as ``L``.
COST = CostRead(SUMMONING_COSTS, "OwlCost", "OptionsListAccount[254+t|0]")

#: What ``OwlCost`` reads besides the row's own level, at none: the upgrades
#: whose levels cut every price (an upgrade's own cut is its level, ``L``), the
#: Megafeathers and the Menagerie.
NO_DISCOUNTS: dict[str, object] = {
    "OptionsListAccount[254]": 0,
    "OptionsListAccount[257]": 0,
    "OptionsListAccount[261]": 0,
    'Summoning("OwlMegafeather",2,0)': 0,
    'Summoning("OwlMegafeather",8,0)': 0,
    'MenagerieStuff("OrionCheapener",t,0)': 1,
}


def cost_formula(source: Source, key: int, cost: float, growth: float) -> str:
    """The cost of upgrade ``key``'s next level at level ``L``, before discounts: ``OwlCost``."""
    lists = {"h": {"Owlz": {key: {1: cost, 2: growth}}}}
    return COST.price(source, [key, 0], {**NO_DISCOUNTS, "CustomLists": lists}).formula


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


class Orion(Subject):
    """Orion's feather upgrades, the bonuses he grants and his Megafeathers."""

    upgrades = Table("upgrade_rows", key="name", files={"image_file": "Orion Upgrade {position}.png"})
    bonuses = Table(
        OrionBonusRepo,
        key="position",
        fields=("bonus", "amount"),
        files={"image_file": "Orion_Bonus_{position}.png"},
    )
    megas = Table(
        "mega_rows",
        key="name",
        fields=("description", "repeat_first", "repeat_step"),
        files={"image_file": "Orion Megafeather {position}.png"},
    )

    def upgrade_rows(self) -> list[dict[str, Any]]:
        """Each upgrade in the game's order, with what the screen fills its marks with."""
        fills = self.source.repo(published(ORION_FILLS)).row()
        out = []
        for key, one in self.source.repo(OrionUpgradeRepo).items():
            at = int(key)
            restart = f"{{{float(fills.restart_base):.10g}^(resets + 1)}}" if fills and fills.restart_base else None
            out.append({
                "name": said(one.name), "text": said(one.description), "unlock": one.unlock,
                "fill_per_level": fills.per_level[at] if fills and at < len(fills.per_level) else None,
                "discount_per_level": fills.discount_per_level if fills else None,
                "restart": restart,
                "cost_formula": cost_formula(self.source, at, float(one.cost), float(one.cost_exponent)),
            })
        return out

    def mega_rows(self) -> list[Any]:
        return [one for one in self.source.repo(MegaRewardFacts).as_list if one.owner == "orion"]
