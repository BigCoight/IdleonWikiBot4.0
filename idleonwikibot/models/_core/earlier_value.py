"""A field's value before a build changed it (``repos/_core/earlier_values.py`` reads them)."""

from __future__ import annotations

from dataclasses import dataclass

from idleonwikibot.models._core.types import GameText

#: A stored field's value, typed as its model declares it: the game's text arrives as a GameText.
StoredValue = GameText | str | float | bool | None


@dataclass(frozen=True)
class EarlierValue:
    """A field's value before a build changed it, shown through the rotation before that build's first."""

    through: int
    before: StoredValue
    after: StoredValue
