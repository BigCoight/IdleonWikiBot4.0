"""One breedability heart."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class BreedingHeart(Model):
    """The breedability a pet needs for its heart to reach ``heart``.

    The heart is the game's index, the ``PetBrd<heart>`` image a pet draws;
    ``heart + 1`` is the heart a player counts.
    """

    heart: Count
    #: The least ``Breeding("2ndMulti")`` that draws this heart.
    multi_required: Numeric
    #: The least breedability, ``Breeding[world + 13][pet]``, that gives that
    #: multiplier.
    breedability_required: Numeric

    class Meta:
        match_on = "heart"

    def render(self) -> str:
        return f"heart {self.heart}: x{self.multi_required:g} at {self.breedability_required:g}"
