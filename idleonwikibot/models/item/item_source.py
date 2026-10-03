"""Where an item comes from."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.enums.source_kind import SourceKind
from idleonwikibot.models.enums.source_named_by import SourceNamedBy
from idleonwikibot.models.types import Numeric, ShippedName


class ItemSource(Model):
    """One place an item can be got, and what kind of place it is.

    Rendering is not a model's job here, so this is one model with a `kind`
    rather than seven near-identical subclasses differing only in the wikitext
    each renders. Identical fields do not earn separate classes.

    ``reference`` is whatever identifies the source within its kind: a monster's
    registration key for a drop, a shop's map index for a purchase, an NPC's
    name for a quest reward. What it means depends on ``kind``, which is why it
    is not called something more specific.

    **A reference is an identifier and is not shown to a reader.** ``name`` is,
    and ``named_by`` says which table produced it. Where a source has no name,
    ``named_by`` says whether it never needed one or whether nothing spells it
    out -- `SourceNamedBy.Kind` against `SourceNamedBy.Unnamed`. Those are
    different answers and a bare count of empty names confuses them.

    **An empty reference is deliberate, not missing.** A recipe's source is the
    anvil and a code grant's is the game's own code; repeating the item's own
    internal name back at a reader standing on the item's page identifies
    nothing, so those routes leave it empty and the kind is the whole answer.
    """

    kind: SourceKind
    reference: str = ""
    #: The plain-text name of the source. Filled wherever any route can name it,
    #: whatever the route; ``named_by`` says which. Empty exactly where
    #: ``named_by`` is `SourceNamedBy.Kind` or `SourceNamedBy.Unnamed`.
    name: str = ""
    #: The wiki page the source links to. **Written by hand and never derived.**
    #: Only `overrides/tables/custom_sources.toml` fills it, because only a
    #: person can say that a source is one page. A monster's display name is not
    #: reliably its page title -- the wiki writes a skilling node as a section
    #: link -- so deriving this would publish broken links that read as answers.
    page: str = ""

    #: How many the source gives, and how often it gives them. Both are absent
    #: for sources that are neither -- a quest reward has a quantity and no
    #: chance; an event box has neither.
    quantity: Numeric | None = None
    chance: Numeric | None = None

    #: The shared drop table this source reached the item through, where it
    #: reached it through one. Tells apart the rows of a monster that reaches
    #: one item through several tables.
    table: str = ""
    #: How many times that table is rolled. Neither a chance nor a quantity; the
    #: chance already accounts for it.
    rolls: Numeric | None = None

    #: What the source waits on: a quest's internal name, or the game's own
    #: words for a condition (`(Enter World 4)`, a Ninja Castle hat's). Empty
    #: for a source that waits on nothing.
    condition: str = ""
    #: The repository this was read out of. **Every source names one**, so a
    #: wrong source is traced back to the route that produced it rather than
    #: argued about, and a route that starts producing nonsense can be found by
    #: the rows it wrote.
    origin: str = ""
    #: Which table gave this source its name, or why it has none.
    named_by: SourceNamedBy = SourceNamedBy.Unnamed
    #: True where the game picks this item from a family when it runs, so the
    #: route is certain and the item is one of several it could give. A reader
    #: showing this to a player says so rather than presenting it as a promise.
    runtime: bool = False
    #: When a time-limited source ran: the event editions, or the Limited
    #: Specials periods by the day each started. Empty for a source that is not
    #: time-limited, and for one the current build alone holds.
    when: list[str] = []
    #: False where the current build no longer hands the item out this way: an
    #: edition's box that gives it no longer, a lineup that has moved on.
    available: bool = True

    class Meta:
        match_on = "reference"
        #: Provenance, and a changelog reader is not who it was written for.
        #: ``origin`` names the repository a source was read out of so a wrong
        #: one can be traced to the route that wrote it; ``named_by`` says which
        #: table produced the name. Both stay on every source and in every
        #: export -- what they do not do is take two lines of a public patch
        #: note each to say `ItemCodeGrantRepo` and `Monster`.
        #:
        #: ``runtime`` is the one a reader could want, and it goes for a
        #: different reason: it is false on all but a handful, and a false on a
        #: row that arrived whole reports nothing. Where it matters, what a
        #: reader needs is the item's page saying the game chooses -- not a
        #: patch note saying the flag turned on.
        hide = ("origin", "named_by", "runtime")

    def render(self) -> str:
        label = self.name or self.reference
        return f"{self.kind}: {label}" if label else str(self.kind)


class ItemSources(Model):
    """Every place one item comes from."""

    item: str
    display_name: ShippedName = None
    sources: list[ItemSource] = []

    class Meta:
        match_on = "item"

    def render(self) -> str:
        return f"{self.display_name or self.item}: {len(self.sources)} sources"
