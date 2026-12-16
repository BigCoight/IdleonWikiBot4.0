"""RoyalArmoryRules: the Royal Armory's constants: its screen fills, marble drops and parchment drops."""

from __future__ import annotations

from idleonwikibot.models._core.types import Numeric
from idleonwikibot.models.world_6.royal_armory.armory_fills import ArmoryFills
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_6.royal_armory.armory_fills_facts import ArmoryFillsFacts
from idleonwikibot.repos.world_6.royal_armory.marble_drops_facts import MarbleDropsFacts
from idleonwikibot.repos.world_6.royal_armory.royal_parchment_drops_facts import (
    RoyalParchmentDropsFacts,
)

#: The one row's key: the primary's.
KEY = "armory"


class RoyalArmoryRulesRow(ArmoryFills):
    """The Royal Armory's constants in one row: its screen fills, marble drops and parchment drops."""

    map_span: int | None = None
    early: Numeric | None = None
    item_stem: str | None = None
    scale: Numeric | None = None
    monster: str | None = None
    royal_class: int | None = None
    item: str | None = None
    chance: Numeric | None = None
    double_row: int | None = None
    other_item: str | None = None
    other_quantity: int | None = None

    class Meta(ArmoryFills.Meta):
        hide = ("double_row", "militia_row", "parchment_row", "savage_row", "support_row", "surplus_row")


class RoyalArmoryRules(Combined[RoyalArmoryRulesRow]):
    """The Royal Armory's constants: its screen fills, marble drops and parchment drops. One row, under the primary's key."""

    primary = ArmoryFillsFacts
    place = Place("Royal Armory", plumbing=True)
    joins = (
        Join(MarbleDropsFacts, key=KEY),
        Join(RoyalParchmentDropsFacts, key=KEY),
    )
