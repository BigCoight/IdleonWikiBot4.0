"""The Fountain's upgrades, each with its price by level (``Cost_FountainUPG``) and what the screen fills its
``$`` with."""

from __future__ import annotations

from idleonwikibot.facts.world_5.the_caverns.caverns_shop_cost_rules import (
    CAVERNS_SHOP_COSTS,
)
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models._core.rule_price import RulePrice
from idleonwikibot.models.world_5.the_caverns.fountain.fountain_upgrade import (
    FountainUpgrade,
)
from idleonwikibot.overrides.constants import pending
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.declared_sections import Reads, entry_of
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.membership import Always, Lacking, Membership
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_declaration import Mode, Rule
from idleonwikibot.repos._core.section import Section
from idleonwikibot.repos.world_5.the_caverns.fountain.fountain_upgrade_fill_repo import (
    FountainUpgradeFillRepo,
)

#: The ragged section holding the not-marbleized list.
NOT_MARBLEIZED_IN = "HolesInfo"
#: Where the Fountain's currencies start among the Hole's resources (``Holes[9]``).
FOUNTAIN_CURRENCIES = pending(30, why="fact: CanWeAfford_FountainUPG pays from Holes[9][30 + column 3]")


def _row_keys(listed: Texts) -> list[str]:
    """The list's ``g_i`` as the rows' keys, ``g:i``."""
    return [":".join(one.split("_")) for one in listed.values]


def marbleizable(reads: Reads) -> Lacking[str]:
    """Whether each upgrade can be marbleized: ``CanWeBUY_Marbleize(g, i)`` is 0 exactly where the not-marbleized
    list names ``g_i``."""
    held = entry_of(reads.version, Texts, NOT_MARBLEIZED_IN, section_index(NOT_MARBLEIZED_IN, "Holes2"))
    return Membership[str].of(None if held is None else _row_keys(held)).lacking()


def currencies(reads: Reads) -> Always:
    """Where the Fountain's currencies start, for every upgrade."""
    return Always(FOUNTAIN_CURRENCIES)


class FountainRow(FountainUpgrade):
    """A Fountain upgrade with its price by level and what the screen fills its ``$`` with."""

    cost: RulePrice | None = None
    #: The Marble cost of marbleizing it once more, by its marble level (``Fount_MarbleizeCost``).
    marble_cost: RulePrice | None = None
    dollar_curve: LevelCurve | None = None
    dollar_shows: str | None = None


class FountainUpgradeRepo(Repository[FountainUpgrade]):
    """``HoleFountUPG``'s three lists, one per water, keyed ``water:index``: every rule indexes an upgrade by both
    (its level is ``Holes[31][g][i]``), and names repeat across the waters."""

    upgrades = Section(FountainUpgrade, "HoleFountUPG", position="index", group="group",
                              joined={"can_marbleize": marbleizable, "currencies_from": currencies}, grouped=True)
    columns_from = "HoleFountUPG"
    place = Place("The Caverns", "Fountain")
    row_key = "{group}:{index}"


class Fountain(Combined[FountainRow]):
    """`FountainUpgradeRepo`'s upgrades with ``Cost_FountainUPG`` by level as ``cost``, ``Fount_MarbleizeCost`` by
    marble level as ``marble_cost``, and the screen's ``$``."""

    primary = FountainUpgradeRepo
    joins = (
        Join(Rule(CAVERNS_SHOP_COSTS, "Cost_FountainUPG", over=FountainUpgradeRepo, args=("group", "index"), mode=Mode.PRICED), into="cost"),
        Join(Rule(CAVERNS_SHOP_COSTS, "Fount_MarbleizeCost", over=FountainUpgradeRepo, args=("group", "index"),
                  mode=Mode.PRICED), into="marble_cost"),
        Join(FountainUpgradeFillRepo, drop=("water", "index"), rename={"curve": "dollar_curve", "shows": "dollar_shows"}),
    )
