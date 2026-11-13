"""Whether the game's code reads each palette colour's bonus, from the ``palette_reads`` fact."""

from __future__ import annotations

from idleonwikibot.facts.world_5.gaming.gaming_palette.palette_reads import PALETTE_READS
from idleonwikibot.models.world_5.gaming.gaming_palette.palette_effect import (
    PaletteEffect,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_5.gaming.gaming_palette.gaming_palette_repo import (
    GamingPaletteRepo,
)


class PaletteEffectRepo(Repository[PaletteEffect]):
    """One row per palette colour, keyed by its name as `GamingPaletteRepo` is: whether a read of the
    code names its number. A build without the fact holds nothing."""

    place = Place("Gaming", "Gaming Palette")
    colours: GamingPaletteRepo

    def build(self) -> None:
        found = self.fact(PALETTE_READS)
        if found is None:
            return
        for place, colour in enumerate(self.colours.as_list):
            self.add(str(colour.name), PaletteEffect(read=place in found.read))
