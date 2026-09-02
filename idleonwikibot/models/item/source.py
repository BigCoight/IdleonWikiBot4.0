"""Where an item comes from."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.enums.source_kind import SourceKind
from idleonwikibot.models.types import Numeric, ShippedName


class Source(Model):
    """One place an item can be got, and what kind of place it is.

    Rendering is not a model's job here, so this is one model with a `kind`
    rather than seven near-identical subclasses differing only in the wikitext
    each renders. Identical fields do not earn separate classes.

    ``reference`` is whatever identifies the source within its kind: a monster's
    name for a drop, a shop's map index for a purchase, an NPC's name for a
    quest reward. What it means depends on ``kind``, which is why it is not
    called something more specific.
    """

    kind: SourceKind
    reference: str = ""
    #: The plain-text name of the source, where one is worth showing.
    name: str = ""
    #: The wiki page the source links to, where the whole source is one link.
    page: str = ""

    #: How many the source gives, and how often it gives them. Both are absent
    #: for sources that are neither -- a quest reward has a quantity and no
    #: chance; an event box has neither.
    quantity: Numeric | None = None
    chance: Numeric | None = None

    #: The repository this was read out of. **Every source names one**, so a
    #: wrong source is traced back to the route that produced it rather than
    #: argued about, and a route that starts producing nonsense can be found by
    #: the rows it wrote.
    origin: str = ""
    #: True where the game picks this item from a family when it runs, so the
    #: route is certain and the item is one of several it could give. A reader
    #: showing this to a player says so rather than presenting it as a promise.
    runtime: bool = False

    class Meta:
        leaf = True
        match_on = "reference"

    def render(self) -> str:
        label = self.name or self.reference or str(self.kind)
        return f"{self.kind}: {label}" if self.name or self.reference else str(self.kind)


class ItemSources(Model):
    """Every place one item comes from."""

    item: str
    display_name: ShippedName = None
    sources: list[Source] = []

    class Meta:
        match_on = "item"

    def render(self) -> str:
        return f"{self.display_name or self.item}: {len(self.sources)} sources"
