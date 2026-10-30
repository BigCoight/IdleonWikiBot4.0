"""The rows of ``overrides/names/named_bonuses``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class NamedBonusesBonus(OverrideRow):
    """A row of ``[[bonus]]``."""

    key: str
    name: str
    system: str
    page: str
    family: str
    text: str
    evidence: str


class NamedBonusesFile(OverrideFile):
    """``overrides/names/named_bonuses``."""

    stem: ClassVar[str] = "named_bonuses"

    bonus: list[NamedBonusesBonus] = []
