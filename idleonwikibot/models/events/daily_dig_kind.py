"""One kind of Daily Dig treasure."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class DailyDigDrop(Model):
    """An item a kind drops, with its quantity as the code computes it from the server's fields."""

    item: str | None = None
    #: The name the item is read from, where the code names it
    #: (``Event_BoxDrop``, the running event's box).
    item_from: str | None = None
    item_computed: str | None = None
    #: The quantity, as the code writes it, each field read shown ``EventFun[n]``.
    quantity: str
    #: How many drops the loops around it make, or the code where not a literal.
    times: Count | str = 1


class DailyDigKind(Model):
    """What one kind of Daily Dig treasure pays.

    Read off the dig's code (``facts.events.daily_dig``). The server string
    ``EventFun`` names the day's treasure; field :attr:`kind_field` is its kind,
    and a kind's payout reads the other fields, written ``EventFun[n]`` (field 5
    is the amount in every archived build). The day's values are the server's.
    """

    kind: Count
    kind_field: Count
    drops: list[DailyDigDrop] = []
    #: The ``OptionsListAccount`` slots the kind raises, and by what.
    raises: dict[str, str] = {}

    class Meta:
        match_on = "kind"

    def render(self) -> str:
        return f"kind {self.kind}"
