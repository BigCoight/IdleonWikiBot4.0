"""The rows of ``overrides/wiki/card_roll_places``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class CardRollPlacesPlace(OverrideRow):
    """A row of ``[[place]]``."""

    group: str
    words: str


class CardRollPlacesFile(OverrideFile):
    """``overrides/wiki/card_roll_places``."""

    stem: ClassVar[str] = "card_roll_places"

    place: list[CardRollPlacesPlace] = []
