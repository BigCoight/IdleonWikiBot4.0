"""GamingSuperbit: each superbit with its place on the board."""

from __future__ import annotations

from idleonwikibot.models._core.term_row import WordsInDescription
from idleonwikibot.models._core.types import Count
from idleonwikibot.models.world_5.gaming.gaming_superbits.gaming_superbits import (
    GamingSuperbit as GamingSuperbitModel,
)
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos.world_5.gaming.gaming_superbits.gaming_superbit_place_repo import (
    GamingSuperbitPlaceRepo,
)
from idleonwikibot.repos.world_5.gaming.gaming_superbits.gaming_superbit_repo import (
    GamingSuperbitRepo,
)


class GamingSuperbitRow(GamingSuperbitModel, WordsInDescription):
    """A superbit with its place on the board."""

    page: Count | None = None
    row: Count | None = None
    column: Count | None = None
    shifted: bool | None = None

    class Meta(GamingSuperbitModel.Meta):
        hide = ("row",)


class GamingSuperbit(Combined[GamingSuperbitRow]):
    """Each superbit with its place on the board."""

    primary = GamingSuperbitRepo
    joins = (Join(GamingSuperbitPlaceRepo, to="position", drop=("index",)),)
