"""An item whose bonus is stated somewhere other than its own entry."""

from __future__ import annotations

from idleonwikibot.models.item.specific.desc_item import DescItem


class BonusItem(DescItem):
    """A described item that also carries a bonus in words.

    Stamps and statues both work this way: the item entry says what the thing
    is, and a separate table says what it does. The bonus is a rendered string
    rather than a number because that is what the tables hold -- "+{% Total
    Damage", with the ``{`` left where the game puts the current value.
    """

    bonus: str
