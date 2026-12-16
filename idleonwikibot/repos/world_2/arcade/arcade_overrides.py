"""The Arcade's hand-kept files, typed: the currencies past the gold balls."""

from __future__ import annotations

from idleonwikibot.models._core.currency import CountedCurrency
from idleonwikibot.models.overrides.names.arcade_currencies import ArcadeCurrenciesFile
from idleonwikibot.repos._core.overrides.files import override_file


def arcade_currencies() -> tuple[CountedCurrency, ...]:
    """``overrides/names/arcade_currencies.toml``."""
    return tuple(override_file(ArcadeCurrenciesFile).currency)



def arcade_currency(counter: int) -> CountedCurrency | None:
    """``arcade_currencies.toml``'s entry for ``counter``, or None where it names none."""
    return next((one for one in arcade_currencies() if one.counter == counter), None)
