"""``Module:Poppy/data.json``: Poppy's fish pond upgrades, her Tar Pit's, her bonuses and her Megafish.

- **Upgrades** and **Tar Fish Upgrades** (`PoppyUpgradeRepo`): twenty upgrades
  in the order the game lists them, the pond's twelve then the Tar Pit's
  eight, each with its picture, the game's text with its `{`, `]` and `~`
  filled from the amount per level, and the cost of a level as a formula on
  ``L`` in the calculator gadget's language, before the player's discounts:
  the pond's ``RooCost``, ``cost × growth^L`` and for its first upgrade ``(1 +
  L) × cost × growth^L``; the Tar Pit's ``RooCost_T``, ``L + cost × growth^L``.
- **Bonuses** (`PoppyBonusRepo`): the bonuses the Bonuses upgrade grants in
  turn, each with its amount per turn.
- **Megafish** (`MegaRewardFacts`): what the final reset gives, the last with
  what its `{` is when first given.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.cost_formula import check, geometric, number
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.world7.mega_reward_facts import MegaRewardFacts
from idleonwikibot.repos.world7.poppy_bonus_repo import PoppyBonusRepo
from idleonwikibot.repos.world7.poppy_upgrade_repo import PoppyUpgradeRepo

#: How many of the upgrades are the pond's; the rest are the Tar Pit's.
POND_UPGRADES = 12

#: The ``Owlz`` row of Poppy's first upgrade (``RooCost``'s ``t`` is the row less this).
FIRST_ROW = 9


#: Pond upgrades whose own level cuts every pond price by this percent a level:
#: theirs too, so their formula carries it.
OWN_CUT = {4: 10}


def cost_formula(key: int, cost: float, growth: float) -> str:
    """The cost of the upgrade on ``Owlz`` row ``key`` at level ``L``, before discounts."""
    position = key - FIRST_ROW
    if position >= POND_UPGRADES:
        return check(f"L + {number(cost)} * pow({number(growth)}, L)")
    if position == 0:
        rule = f"(1 + L) * {number(cost)} * pow({number(growth)}, L)"
    else:
        rule = geometric(cost, growth)
    if position in OWN_CUT:
        rule = f"{rule} / (1 + {number(OWN_CUT[position])} * L / 100)"
    return check(rule)


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


class Poppy(Subject):
    """Poppy's fish pond upgrades, her Tar Pit's, her bonuses and her Megafish."""

    upgrades = Table("pond_rows", key="name", files={"image_file": "Poppy_Upgrade_{position}.png"})
    tarUpgrades = Table("tar_rows", key="name", files={"image_file": "Poppy_Tar Upgrade_{position}.png"})
    bonuses = Table(
        PoppyBonusRepo,
        key="position",
        fields=("bonus", "amount"),
        files={"image_file": "Poppy_Bonus_{position}.png"},
    )
    megas = Table(
        "mega_rows",
        key="name",
        fields=("description", "repeat_first", "repeat_step"),
        files={"image_file": "Poppy Megafish {position}.png"},
    )

    def upgrade_rows(self) -> list[dict[str, Any]]:
        """Every upgrade, the pond's then the Tar Pit's; one without a bonus fills no mark."""
        return [
            {
                "name": said(one.name), "text": said(one.description), "per_level": one.bonus_per_level or None,
                "cost_formula": cost_formula(int(key), float(one.cost), float(one.cost_exponent)),
            }
            for key, one in self.source.repo(PoppyUpgradeRepo).items()
        ]

    def pond_rows(self) -> list[dict[str, Any]]:
        return self.upgrade_rows()[:POND_UPGRADES]

    def tar_rows(self) -> list[dict[str, Any]]:
        return self.upgrade_rows()[POND_UPGRADES:]

    def mega_rows(self) -> list[Any]:
        return [one for one in self.source.repo(MegaRewardFacts).as_list if one.owner == "poppy"]
