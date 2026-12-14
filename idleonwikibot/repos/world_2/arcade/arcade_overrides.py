"""The Arcade's hand-kept files, typed: the currencies past the gold balls, the rotations each
build rewords the shop at."""

from __future__ import annotations

from idleonwikibot.core.store.versions import build_position
from idleonwikibot.models._core.currency import CountedCurrency
from idleonwikibot.models.overrides.names.arcade_currencies import ArcadeCurrenciesFile
from idleonwikibot.models.overrides.wiki.arcade_rotations import ArcadeRotationsFile
from idleonwikibot.models.world_2.arcade.arcade_rotation import ArcadeRotation
from idleonwikibot.repos._core.overrides.files import override_file


def arcade_currencies() -> tuple[CountedCurrency, ...]:
    """``overrides/names/arcade_currencies.toml``."""
    return tuple(override_file(ArcadeCurrenciesFile).currency)


def arcade_currency(counter: int) -> CountedCurrency | None:
    """``arcade_currencies.toml``'s entry for ``counter``, or None where it names none."""
    return next((one for one in arcade_currencies() if one.counter == counter), None)


def arcade_rotations() -> tuple[ArcadeRotation, ...]:
    """``overrides/wiki/arcade_rotations.toml``, in build order."""
    return tuple(sorted(override_file(ArcadeRotationsFile).build, key=_position))


def _position(rotation: ArcadeRotation) -> tuple[int, int]:
    return build_position(rotation.build)
