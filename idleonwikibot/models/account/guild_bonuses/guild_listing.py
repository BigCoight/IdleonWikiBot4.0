"""GuildBonusListing, GuildTaskListing, GuildGiftboxListing."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.common.scaling import Scaling
from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.types import Count, ItemId, Numeric
from idleonwikibot.models.account.guild_bonuses.guild_task import GuildTask


class GuildBonusListing(Model):
    """One guild bonus in the game's order: its name and text, its growth (``scaling``; every guild bonus has one),
    highest level, the bonus it needs first by name and at what level
    (``required_level`` only where it needs one), its GP cost and increase, and what the screen adds: its second
    line (``continued``), the number its ``}`` is taken from and the members its ``]`` starts at."""

    name: str
    text: str
    max_level: Count
    needs: str | None
    needs_level: Count
    gp_base_cost: Count
    gp_increase: Count
    required_level: Count | None
    scaling: Scaling
    continued: str | None
    inverse_of: Numeric | None
    members_from: Numeric | None

    class Meta:
        costs = (Cost(
            formula="{gp_base_cost} + {gp_increase} * L", currency="GP", levels="max_level",
        ),)


class GuildTaskListing(GuildTask):
    """A guild task that is a task, and whether it is ``daily`` or ``weekly`` by the points it pays."""

    kind: str


class GuildGiftboxListing(Model):
    """One outcome of a Guild Giftbox, from 1 in the code's order: the item, its type, how many (one figure, or
    from ``low`` to ``high``; ``quantity_kind`` says which) and its chance."""

    position: int
    item: ItemId | None
    type: str | None
    quantity: Numeric | None
    low: Numeric | None
    high: Numeric | None
    chance: Numeric | None
    quantity_kind: str

    class Meta:
        hide = ("position",)
