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
- **Megafish** (`MegaRewardRepo`): what the final reset gives, the last with
  what its `{` is when first given.

The keys the unconverted ``Module:Poppy`` reads (bonuses, megas, upgrades,
tarUpgrades) are published beside the declared tables until nothing reads them.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.cost_formula import check, geometric, number
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.world7.mega_reward_repo import MegaRewardRepo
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


def bonuses(source: Source) -> list[dict[str, object]]:
    """Each bonus: the label the game draws and what its ``{`` is per turn."""
    return [{"text": said(one.bonus), "amount": one.amount} for one in source.repo(PoppyBonusRepo).as_list]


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
        if one.owner == "poppy"
    ]


def _upgrade_columns(picture: str) -> list[Any]:
    """An upgrade table's columns, its pictures named ``<picture><position>.png``."""
    return [
        col.picture('colspan="2" | Upgrade', file=picture + "{position}.png", id="image"),
        col.plain(None, "name"),
        # { is the bonus, ] 1 plus it in hundredths, ~ it as a discount.
        col.text("Effect", "text", id="effect", fill={
            "{": col.per_level(field="per_level"),
            "]": col.per_level(field="per_level", scale=0.01, before="(1 + ", after=")"),
            "~": col.per_level(field="per_level", before="100 × (1 − 1 ÷ (1 + ", after=" ÷ 100))"),
        }, costs=col.costs(formula="cost_formula", note="Before discounts.")),
    ]


class Poppy(Subject):
    """Poppy's fish pond upgrades, her Tar Pit's, her bonuses and her Megafish."""

    upgrades = Table("pond_rows", key="name", caption="Upgrades", columns=_upgrade_columns("Poppy_Upgrade_"))
    tarUpgrades = Table("tar_rows", key="name", caption="Tar Fish Upgrades",
                        columns=_upgrade_columns("Poppy_Tar Upgrade_"))
    bonuses = Table(
        PoppyBonusRepo, key="position", caption="Bonuses from Poppy",
        columns=[
            col.picture("Image", file="Poppy_Bonus_{position}.png", id="image"),
            col.text("Bonus per Level", "bonus", fill={"{": col.amount(field="amount")}),
        ],
    )
    megas = Table(
        "mega_rows", key="name", caption="Megafish",
        columns=[
            col.picture('colspan="2" | Megafish', file="Poppy Megafish {position}.png", id="image"),
            col.plain(None, "name"),
            # The last Megafish repeats: its { is what it gives when first given.
            col.text("Description", "description", id="effect", fill={"{": col.amount(field="repeat_first")}),
        ],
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
        return [one for one in self.source.repo(MegaRewardRepo).as_list if one.owner == "poppy"]

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:Poppy`` reads until its tables are drawn from ``_tables``."""
        source = self.source
        rows: list[dict[str, Any]] = [
            {
                "key": key,
                "name": said(one.name),
                "text": said(one.description),
                "perLevel": one.bonus_per_level,
                "cost": one.cost,
                "costExponent": one.cost_exponent,
                "costFormula": cost_formula(int(key), float(one.cost), float(one.cost_exponent)),
                "unlock": one.unlock,
            }
            for key, one in source.repo(PoppyUpgradeRepo).items()
        ]
        return {
            "bonuses": bonuses(source),
            "megas": megas(source),
            "upgrades": rows[:POND_UPGRADES],
            "tarUpgrades": rows[POND_UPGRADES:],
        }
