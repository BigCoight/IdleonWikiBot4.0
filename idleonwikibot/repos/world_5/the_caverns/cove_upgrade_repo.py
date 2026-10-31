"""The Cove's upgrades, each with its price by level (``Cglunko_upgCost``) and its first price."""

from __future__ import annotations

from idleonwikibot.facts.world_5.the_caverns.caverns_shop_cost_rules import (
    CAVERNS_SHOP_COSTS,
)
from idleonwikibot.models._core.rule_price import RulePrice
from idleonwikibot.models._core.types import shipped
from idleonwikibot.models.world_5.the_caverns.cove_upgrade import CoveUpgrade
from idleonwikibot.overrides.constants import bot_parameter, pending
from idleonwikibot.repos._core.across import Across
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.declared import Priced
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.levelled import At
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.game_lists.rando_listo2_repo import RandoListo2Repo

#: The game's miscellaneous lists the Cove's four sit in, as their repository names them.
(RANDO_LISTO2,) = RandoListo2Repo.sections
#: The name the game gives a Cove upgrade it has not made.
UNMADE = "IDK_Broh"
#: The shape item an upgrade is paid in, its slot left for the upgrade to fill.
SHAPE_ITEM = pending("HoleGshape{}", why="fact: the Cove screen's shape counter, floor(i / 2) + 6p past the first page")
#: The level a Cove upgrade's first price is read at, before any is bought.
FIRST = bot_parameter(0, why="the Cove upgrade level its first price is read at, before any level is bought")


class CoveRow(CoveUpgrade):
    """A Cove upgrade with its price by level and its first price."""

    cost: RulePrice | None = None
    cost_times: float | None = None


class CoveUpgradeRepo(Repository[CoveUpgrade]):
    """The Cove's four lists of the game's miscellaneous lists, side by side, keyed by the upgrade's position. An
    upgrade the game has not made keeps its place: the lists share one index."""

    upgrades = Across(CoveUpgrade, RANDO_LISTO2, position="index", fixed={"shape_item": SHAPE_ITEM},
                      name="CoveUpgradeNames", description="CoveUpgradeTexts", bonus_per_level="Cglunko_upgBon",
                      cost_base="Cglunko_upgCost")
    place = Place("The Caverns", "Cove")

    def is_placeholder(self, key: str, value: CoveUpgrade) -> bool:
        """An upgrade the game has not made, by its name."""
        return shipped(value.name) == UNMADE


class Cove(Combined[CoveRow]):
    """`CoveUpgradeRepo`'s upgrades with ``Cglunko_upgCost`` by level as ``cost`` and the first price, as the screen
    rounds it, as ``cost_times``."""

    primary = CoveUpgradeRepo
    joins = (
        Join(Priced(CAVERNS_SHOP_COSTS, "Cglunko_upgCost", over=CoveUpgradeRepo, args=("index",)), into="cost"),
        Join(At(CAVERNS_SHOP_COSTS, "Cglunko_upgCost", over=CoveUpgradeRepo, args=("index",), arguments=(FIRST,),
                page={"L": FIRST}, shown="round"), drop=("level",), rename={"value": "cost_times"}),
    )
