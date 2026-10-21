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

from idleonwikibot.core.wiki.rule_formula import CostRead, RuleRefused, table_row
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import FactMissing, Subject, Table, needs
from idleonwikibot.facts.world7.table_rules import SUMMONING_COSTS
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.misc.cost_rule_repo import CostRuleRepo
from idleonwikibot.repos.world7.mega_reward_facts import MegaRewardFacts
from idleonwikibot.repos.world7.poppy_bonus_repo import PoppyBonusRepo
from idleonwikibot.repos.world7.poppy_upgrade_repo import PoppyUpgradeRepo

#: The pond's upgrades, ``RooCost``, and the Tar Pit's, ``RooCost_T``, each read
#: with an upgrade's level as ``L``.
POND = CostRead(SUMMONING_COSTS, "RooCost", "OptionsListAccount[268+t|0]")
TAR_PIT = CostRead(SUMMONING_COSTS, "RooCost_T", "OptionsListAccount[297+t|0]")

#: The table both rules read an upgrade's price from, at the row ``t`` plus their own first row.
OWLZ = "CustomLists.h.Owlz"

#: What the rules read besides the row's own level, at none: the upgrades whose
#: levels cut every pond price (an upgrade's own cut is its level, ``L``), the
#: Megafeather, the event shop, the reset bonus and the Menagerie.
NO_DISCOUNTS: dict[str, object] = {
    "OptionsListAccount[268]": 0,
    "OptionsListAccount[272]": 0,
    "OptionsListAccount[300]": 0,
    "OptionsListAccount[304]": 0,
    'Summoning("EventShopOwned",52,0)': 0,
    'Summoning("RooMegafeather",10,0)': 0,
    'Summoning("RooRESETbon",2,0)': 0,
    'MenagerieStuff("PoppyCheapener",t,0)': 1,
}


def first_rows(source: Source) -> tuple[int, int]:
    """The ``Owlz`` rows of the pond's first upgrade and the Tar Pit's, from the rules."""
    repo = source.repo(CostRuleRepo)
    pond = needs(repo.rule(SUMMONING_COSTS, POND.key), "the summoning_cost_rules code fact")
    tar = needs(repo.rule(SUMMONING_COSTS, TAR_PIT.key), "the summoning_cost_rules code fact")
    try:
        return table_row(pond, OWLZ, [0, 0]), table_row(tar, OWLZ, [0, 0])
    except RuleRefused as error:
        raise FactMissing(str(error)) from error


def cost_formula(source: Source, key: int, cost: float, growth: float) -> str:
    """The cost of the upgrade on ``Owlz`` row ``key`` at level ``L``, before discounts."""
    pond, tar = first_rows(source)
    read, t = (TAR_PIT, key - tar) if key >= tar else (POND, key - pond)
    lists = {"h": {"Owlz": {key: {1: cost, 2: growth}}}}
    return read.price(source, [t, 0], {**NO_DISCOUNTS, "CustomLists": lists}).formula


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
                "cost_formula": cost_formula(self.source, int(key), float(one.cost), float(one.cost_exponent)),
            }
            for key, one in self.source.repo(PoppyUpgradeRepo).items()
        ]

    def pond_rows(self) -> list[dict[str, Any]]:
        pond, tar = first_rows(self.source)
        return self.upgrade_rows()[:tar - pond]

    def tar_rows(self) -> list[dict[str, Any]]:
        pond, tar = first_rows(self.source)
        return self.upgrade_rows()[tar - pond:]

    def mega_rows(self) -> list[Any]:
        return [one for one in self.source.repo(MegaRewardFacts).as_list if one.owner == "poppy"]
