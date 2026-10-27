"""GamingPalette: each palette colour with its place on the board."""

from __future__ import annotations

from idleonwikibot.models.world5.gaming_palette import GamingPalette as GamingPaletteModel
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos.world5.gaming_palette_place_repo import GamingPalettePlaceRepo
from idleonwikibot.repos.world5.gaming_palette_repo import GamingPaletteRepo


class GamingPalette(Combined[GamingPaletteModel]):
    """Each palette colour with its place on the board."""

    primary = GamingPaletteRepo
    joins = (Join(GamingPalettePlaceRepo, to="position", drop=("index",)),)
