"""What a price is paid in: an item where one counts the currency, else the name the game writes.

A shop that takes its price from an ``OptionsListAccount`` counter names no currency of its own:
the counter is bound to its item, or to the name the game writes for it, in a hand-kept file of
:data:`CountedCurrency` rows. A page publishes a :class:`Currency` as the item's name, or the name.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping

from pydantic import ConfigDict, model_validator

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.override_row import Evidence, OverrideRow
from idleonwikibot.models._core.types import ItemId


class Currency(Model):
    """A price's currency: an item, or a name the game writes where no item holds it."""

    model_config = ConfigDict(frozen=True)

    item: ItemId | None = None
    name: str | None = None

    def published_as(self, item_name: Callable[[str], str]) -> str:
        """The currency as a page names it."""
        return item_name(self.item) if self.item else str(self.name)


class CountedItem(OverrideRow):
    """A currency counter that counts an item: its name is the item's."""

    #: The ``OptionsListAccount`` index, as the code fact that reads the price names it.
    counter: int
    item: str
    #: The currency the counter is paid in: the item. Made from ``item``, never written in the file.
    currency: Currency

    @model_validator(mode="before")
    @classmethod
    def _paid_in(cls, written: Mapping[str, object]) -> dict[str, object]:
        item = written.get("item")
        return {**written, "currency": Currency(item=ItemId(item)) if isinstance(item, str) else None}


class CountedName(OverrideRow):
    """A currency counter no item holds: its name as the game's text writes it, with the text that shows it."""

    counter: int
    name: str
    evidence: Evidence
    #: The currency the counter is paid in: the name. Made from ``name``, never written in the file.
    currency: Currency

    @model_validator(mode="before")
    @classmethod
    def _paid_in(cls, written: Mapping[str, object]) -> dict[str, object]:
        name = written.get("name")
        return {**written, "currency": Currency(name=name) if isinstance(name, str) else None}


#: A row of a currency-counter file: one of its two shapes.
CountedCurrency = CountedItem | CountedName
