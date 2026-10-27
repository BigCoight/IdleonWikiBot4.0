"""How a companion is come by: the pool it is pulled from, or the list it is on."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count

#: How many rarity bands a pulled pool has. The game writes five cut points per
#: pool and the wiki colours its table in five, which is the same five.
BANDS = 5


class CompanionPool(Model):
    """One group of companions, and how a player comes by them.

    `CompanionSetsInfo` holds two shapes and this is both, because to a reader
    they answer one question. A **pulled** pool is a run of consecutive rows of
    `CompanionDB` with five rarity cut points; a **listed** group is companion
    ids written out, with no cut points, and the game draws it as a section of
    its own beneath the pulled pools.

    **The game names two of the five and draws the names as pictures.** The
    heading over each listed group is one character of font 472, and cropping
    the glyph out of the font reads it: `U+63E1` is *Exclusive Pets* and
    `U+8A89` is *Spectacular Pets*. They are written down in
    `overrides/tables/companion_odds.toml` because a glyph is not text and
    nothing can read it again at run time.

    The three pulled pools get no heading **here**, but the game names them on
    its other screens: Legacy, Fallen Spirits and Shallow Waters are the banner
    headings in the Pet Park. Those are read off a screen by a person rather
    than extracted, so they live in the same override file as the two glyphs.
    """

    #: Where the game lists it, and the only stable way to refer to one.
    order: Count
    #: What the game calls it, where it calls it anything. Two of the five
    #: groups get a drawn heading and three do not, so this is empty for a
    #: pulled pool -- the wiki's names for those are its editors' and are not
    #: the game's.
    name: str = ""
    #: Whether this banner is priced by per-companion weights rather than by
    #: the shared threshold table. **True only for Legacy**, which the game
    #: runs on five food tiers of multipliers where the others run on four
    #: cumulative bands; the two share no numbers.
    weighted: bool = False
    #: The rows of `CompanionDB` this group holds, by index.
    members: list[int] = []
    #: The last index of each rarity band, for a pulled pool. Empty for a
    #: listed group, which the game gives no bands and the wiki no colours.
    bands: list[int] = []

    class Meta:
        match_on = "order"
        hide = ("order",)

    @property
    def is_pulled(self) -> bool:
        """Whether a player pulls from this, as against being given it."""
        return len(self.bands) == BANDS

    def band_of(self, member: int) -> int | None:
        """Which rarity band a member sits in, counting from the rarest.

        Returns:
            None for a listed group, which has no bands at all -- rather than a
            nought, which would read as "the rarest".
        """
        if not self.is_pulled or member not in self.members:
            return None
        for at, edge in enumerate(self.bands):
            if member <= edge:
                return at
        return None

    def bands_of(self) -> list[list[int]]:
        """Each band's members as positions in this banner, rarest first.

        The weighted pricing needs the whole grouping at once rather than one
        companion's band, because a band is clipped as a band: its members
        share what is left of the pool between them.
        """
        if not self.is_pulled or not self.members:
            return []
        first = self.members[0]
        out: list[list[int]] = []
        low = first
        for edge in self.bands:
            out.append([one - first for one in range(low, edge + 1)])
            low = edge + 1
        return out

    def band_size(self, band: int) -> int:
        """How many companions share one band, which is what splits its share."""
        edges = [self.members[0] - 1, *self.bands] if self.members else []
        return edges[band + 1] - edges[band] if len(edges) > band + 1 else 0

    def render(self) -> str:
        return str(self.order)
