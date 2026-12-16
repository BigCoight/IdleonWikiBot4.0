"""One outcome of using an item whose use rolls."""

from __future__ import annotations

from idleonwikibot.models._core.stepped_draw import SteppedDraw
from idleonwikibot.models._core.types import Count, Numeric
from idleonwikibot.models.account.guild_bonuses.roll_outcome import RollOutcome


class ItemUseOutcome(RollOutcome):
    """One thing an item hands out when used: the Gem Envelope's gems, the Skeleton Key's prizes.

    ``used`` is the item used. An outcome is an item and its quantity, or
    :attr:`account_slot`, an ``OptionsListAccount`` slot the use raises by
    the quantity; what a slot holds is the wiki's to name, and the slots it
    does not know are on the developer list. :attr:`times` is how many times the
    use hands the outcome out, where a loop repeats it.
    """

    used: str
    account_slot: Count | None = None
    times: Numeric | None = None
    times_low: Numeric | None = None
    times_high: Numeric | None = None
    times_computed: str | None = None
    #: Where the quantity is stepped by a power of a uniform draw, its four numbers.
    quantity_stepped: SteppedDraw | None = None
    #: Where the item given is one picked at random from a `RANDOlist` entry,
    #: that entry's items: `item_computed` names the entry, this lists it.
    item_pool: list[str] = []

    def render(self) -> str:
        if self.account_slot is not None:
            return f"{self.used}: OptionsListAccount[{self.account_slot}]"
        return f"{self.used}: {super().render()}"

    class Meta(RollOutcome.Meta):
        hide = ("account_slot",)
