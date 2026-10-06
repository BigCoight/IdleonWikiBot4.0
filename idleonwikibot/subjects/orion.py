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
- **Megafeathers** (`MegaRewardRepo`): what the final reset gives, the last
  with what its `{` is when first given.

The keys the unconverted ``Module:Orion`` reads (bonuses, megas,
discountPerLevel, restartBase, upgrades) are published beside the declared
tables until nothing reads them.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.cost_formula import check, geometric, number
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.world7.mega_reward_repo import MegaRewardRepo
from idleonwikibot.repos.world7.orion_bonus_repo import OrionBonusRepo
from idleonwikibot.repos.world7.orion_fills_repo import OrionFillsRepo
from idleonwikibot.repos.world7.orion_upgrade_repo import OrionUpgradeRepo

#: ``OwlCost`` holds the first upgrade's growth at least this, and prices it by
#: the level as well.
FIRST_GROWTH_FLOOR = 1.05

#: Upgrades whose own level cuts every price ``OwlCost`` gives, by this percent a
#: level: theirs too, so their formula carries it. Another upgrade's price is
#: given before them, as before the player's other discounts.
OWN_CUT = {3: 10, 7: 20}


def cost_formula(key: int, cost: float, growth: float) -> str:
    """The cost of upgrade ``key``'s next level at level ``L``, before discounts: ``OwlCost``."""
    if key == 0:
        rule = f"{number(cost)} * L * pow({number(max(FIRST_GROWTH_FLOOR, growth))}, L)"
    else:
        rule = geometric(cost, growth)
    if key in OWN_CUT:
        rule = f"{rule} / (1 + {number(OWN_CUT[key])} * L / 100)"
    return check(rule)


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def bonuses(source: Source) -> list[dict[str, object]]:
    """Each bonus: the label the game draws and what its ``{`` is per turn."""
    return [{"text": said(one.bonus), "amount": one.amount} for one in source.repo(OrionBonusRepo).as_list]


def megas(source: Source) -> list[dict[str, object]]:
    """Each reward the final reset gives, in order."""
    return [
        {
            "name": said(one.name),
            "text": said(one.description),
            "repeatFirst": one.repeat_first,
            "repeatStep": one.repeat_step,
        }
        for one in source.repo(MegaRewardRepo).as_list
        if one.owner == "orion"
    ]


class Orion(Subject):
    """Orion's feather upgrades, the bonuses he grants and his Megafeathers."""

    upgrades = Table(
        "upgrade_rows", key="name", caption="Upgrades",
        columns=[
            col.picture("Image", file="Orion Upgrade {position}.png", id="image"),
            col.plain("Name", "name"),
            col.amount("Feathers to Unlock", "unlock"),
            # The screen's own fills: } per level, @ a discount per level, { the
            # restart multiplier (the restart base to the resets made plus one).
            col.text("Bonus Per Level", "text", id="effect", fill={
                "}": col.per_level(field="fill_per_level"),
                "@": col.per_level(field="discount_per_level", before="100 × (1 − 1 ÷ (1 + ", after=" ÷ 100))"),
                "{": col.plain(field="restart"),
            }, costs=col.costs(formula="cost_formula", note="Before discounts.")),
        ],
    )
    bonuses = Table(
        OrionBonusRepo, key="position", caption="Bonuses of Orion",
        columns=[
            col.picture("Image", file="Orion_Bonus_{position}.png", id="image"),
            col.text("Stat Bonus per Upgrade", "bonus", fill={"{": col.amount(field="amount")}),
        ],
    )
    megas = Table(
        "mega_rows", key="name", caption="Megafeathers",
        columns=[
            col.picture("Image", file="Orion Megafeather {position}.png", id="image"),
            col.plain("Name", "name"),
            # The last Megafeather repeats: its { is what it gives when first given.
            col.text("Description", "description", id="effect", fill={"{": col.amount(field="repeat_first")}),
        ],
    )

    def upgrade_rows(self) -> list[dict[str, Any]]:
        """Each upgrade in the game's order, with what the screen fills its marks with."""
        fills = self.source.repo(OrionFillsRepo).by_key.get("orion")
        out = []
        for key, one in self.source.repo(OrionUpgradeRepo).items():
            at = int(key)
            restart = f"{{{float(fills.restart_base):.10g}^(resets + 1)}}" if fills and fills.restart_base else None
            out.append({
                "name": said(one.name), "text": said(one.description), "unlock": one.unlock,
                "fill_per_level": fills.per_level[at] if fills and at < len(fills.per_level) else None,
                "discount_per_level": fills.discount_per_level if fills else None,
                "restart": restart,
                "cost_formula": cost_formula(at, float(one.cost), float(one.cost_exponent)),
            })
        return out

    def mega_rows(self) -> list[Any]:
        return [one for one in self.source.repo(MegaRewardRepo).as_list if one.owner == "orion"]

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:Orion`` reads until its tables are drawn from ``_tables``."""
        source = self.source
        fills = source.repo(OrionFillsRepo).by_key.get("orion")
        return {
            "bonuses": bonuses(source),
            "megas": megas(source),
            "discountPerLevel": fills.discount_per_level if fills else None,
            "restartBase": fills.restart_base if fills else None,
            "upgrades": [
                {
                    "key": key,
                    "name": said(one.name),
                    "text": said(one.description),
                    "perLevel": one.bonus_per_level,
                    "fillPerLevel": fills.per_level[int(key)] if fills and int(key) < len(fills.per_level) else None,
                    "cost": one.cost,
                    "costExponent": one.cost_exponent,
                    "costFormula": cost_formula(int(key), float(one.cost), float(one.cost_exponent)),
                    "unlock": one.unlock,
                }
                for key, one in source.repo(OrionUpgradeRepo).items()
            ],
        }
