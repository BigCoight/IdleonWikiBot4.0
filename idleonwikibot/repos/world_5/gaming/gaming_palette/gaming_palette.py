"""GamingPalette: each palette colour with its place on the board."""

from __future__ import annotations

from idleonwikibot.models._core.term_row import WordsInBonus
from idleonwikibot.models._core.types import Count
from idleonwikibot.models.world_5.gaming.gaming_palette.gaming_palette import (
    GamingPalette as GamingPaletteModel,
)
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos.world_5.gaming.gaming_palette.gaming_palette_place_repo import (
    GamingPalettePlaceRepo,
)
from idleonwikibot.repos.world_5.gaming.gaming_palette.gaming_palette_repo import (
    GamingPaletteRepo,
)
from idleonwikibot.repos.world_5.gaming.gaming_palette.palette_effect_repo import (
    PaletteEffectRepo,
)


class GamingPaletteRow(GamingPaletteModel, WordsInBonus):
    """A palette colour with its place on the board."""

    page: Count | None = None
    row: Count | None = None
    column: Count | None = None
    shifted: bool | None = None
    read: bool | None = None

    class Meta(GamingPaletteModel.Meta):
        hide = ("row", "read")


class GamingPalette(Combined[GamingPaletteRow]):
    """Each palette colour with its place on the board."""

    primary = GamingPaletteRepo
    joins = (Join(GamingPalettePlaceRepo, to="position", drop=("index",)), Join(PaletteEffectRepo))
