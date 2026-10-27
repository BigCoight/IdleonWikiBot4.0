"""The Arcade's hand-kept files, typed: the currencies past the gold balls, the rotations each
build rewords the shop at."""

from __future__ import annotations

from idleonwikibot.core.store.labels import release_order
from idleonwikibot.models.world_2.arcade.arcade_currency import ArcadeCurrency
from idleonwikibot.models.world_2.arcade.arcade_rotation import ArcadeRotation
from idleonwikibot.repos._core.overrides.rows import override_rows


def arcade_currencies() -> tuple[ArcadeCurrency, ...]:
    """``overrides/names/arcade_currencies.toml``."""
    return override_rows("arcade_currencies", "currency", ArcadeCurrency)


def arcade_rotations() -> tuple[ArcadeRotation, ...]:
    """``overrides/wiki/arcade_rotations.toml``, in release order."""
    rows: tuple[ArcadeRotation, ...] = override_rows("arcade_rotations", "build", ArcadeRotation)
    return tuple(sorted(rows, key=lambda one: release_order(one.build)))
