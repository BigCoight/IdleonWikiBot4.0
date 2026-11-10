"""PetMartBundle."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText


class PetMartBundle(Model):
    """One evolving bundle the Pet Mart's bundle panel offers (`GemShopEvolvingBundle`), with its pet's
    name and its place in the order the server offers the bundles (``offered``, from 1; None where the
    server's order does not name it)."""

    name: DisplayText
    pet: str
    offered: int | None
    gems: Count
    crystals: Count
    #: The price in whole dollars plus one, as the panel's row holds it.
    price_dollars: Count
