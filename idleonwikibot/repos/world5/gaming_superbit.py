"""GamingSuperbit: each superbit with its place on the board."""

from __future__ import annotations

from idleonwikibot.models.world5.gaming_superbits import (
    GamingSuperbit as GamingSuperbitModel,
)
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos.world5.gaming_superbit_place_repo import GamingSuperbitPlaceRepo
from idleonwikibot.repos.world5.gaming_superbit_repo import GamingSuperbitRepo


class GamingSuperbit(Combined[GamingSuperbitModel]):
    """Each superbit with its place on the board."""

    primary = GamingSuperbitRepo
    joins = (Join(GamingSuperbitPlaceRepo, to="position", drop=("index",)),)
