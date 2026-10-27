"""Which Gem Shop bundle a companion is sold in."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class CompanionBundle(Model):
    """One companion that is bought rather than pulled.

    The game holds this as a map from a row of `CompanionDB` to a bundle id,
    and the screen that draws it does two things with the pair: it marks the
    companion unowned when ``BundlesReceived`` does not hold that bundle, and
    it opens the Gem Shop on that bundle when the row is clicked. So a row here
    is exactly the claim *this companion is sold, there*.

    **The bundle id is not a name.** ``bon_c`` and ``ban_a`` are the Gem Shop's
    own keys, and the two prefixes are the game's own division -- fifteen
    ``bon_`` against four ``ban_`` -- which nothing in the data explains.
    """

    #: The row of `CompanionDB` this is about.
    member: Count
    #: The Gem Shop's key for the bundle, e.g. ``bon_c``.
    bundle: str

    class Meta:
        match_on = "member"

    def render(self) -> str:
        return self.bundle
