"""Everything that drops one item, gathered from the other side of the tables."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Numeric, ShippedName
from idleonwikibot.models.items.drop_route import DropRoute


class DetDrop(Model):
    """One monster that drops an item, and how often.

    A monster reaching an item through a shared drop table has its chance
    multiplied through the chain, so the chance reads as the odds of that
    monster dropping that item -- not the odds of the table dropping it once the
    monster has already rolled onto the table.

    **The quantity is not multiplied through**, because the game does not
    multiply it: `GenerateMonsterDrops` feeds the parent row's result in as the
    number of attempts on the table and then takes each item's own quantity.
    """

    source: str
    #: Whether the monster's own list names the item or a shared table does. The
    #: chance on a `SharedTable` drop is two rolls multiplied, so a reader
    #: checking it against the game will find that number nowhere and both halves
    #: in `DropTableSourceRepo` and `DropTableRepo`.
    route: DropRoute
    chance: Numeric
    quantity: Numeric
    #: The shared table the monster rolled to reach the item, where it reached
    #: it through one. What tells two rows of the same monster apart.
    table: str = ""
    #: How many times the monster rolls that table. The game scales its attempts
    #: on the table by this, so it multiplies the rate without touching either
    #: the chance or the quantity -- `round(rolls * successes)` attempts.
    rolls: Numeric | None = None

    class Meta:
        match_on = "source"
        #: Whether the monster drops this itself or through a shared table. The
        #: distinction is why the chance is what it is and it belongs in the export;
        #: on a patch note it is a fact about how two numbers were multiplied.
        hide = ("route", "source")

    def render(self) -> str:
        return f"{self.source} ({self.chance:g})"


class DetDrops(Model):
    """Every monster that drops one item.

    The drop tables answer "what does this monster drop"; this is the same data
    read the other way, which is what an item's wiki page shows. The name is the
    fork's and is kept because renaming a repository with no section of its own
    cannot be evidenced the way `overrides/names/port_map.toml` requires.
    """

    item: str
    sources: list[DetDrop] = []
    #: The dropped item's shipped name.
    display_name: ShippedName = None


    class Meta:
        match_on = "item"
        hide = ("sources",)

    def render(self) -> str:
        return f"{self.item}: {len(self.sources)} sources"
