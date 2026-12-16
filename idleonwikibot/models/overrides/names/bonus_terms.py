"""The rows of ``overrides/names/bonus_terms``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class BonusTermsSource(OverrideRow):
    """A row of ``[[source]]``: the game code a stat's term is, and the repository it reads."""

    call: str = ""
    table: str = ""
    save: str = ""
    dispatch: str = ""
    prefix: str = ""
    #: Left out where the called code shows it (`core.bonuses.code_keys`).
    key: int | list[int] | None = None
    key_min: int | None = None
    key_max: int | None = None
    key_offset: int = 0
    key_times: int = 1
    descends: bool = False
    key_divisor: int = 0
    key_prefix: str = ""
    slot: int | None = None
    slot_from: int = 0
    slot_per: int = 1
    effect: int | None = None
    repository: str = ""
    match: str = ""
    reading: str = ""
    text: str = ""
    via_repository: str = ""
    via_match: str = ""
    via_value: str = ""
    normalise: str = "same"
    where: str = ""
    rule: str = ""
    evidence: str = ""


class BonusTermsCavern(OverrideRow):
    """A row of ``[[cavern]]``: a cavern's name by its index, which a place of a stat is named by."""

    index: int
    name: str
    evidence: str = ""


class BonusTermsFile(OverrideFile):
    """``overrides/names/bonus_terms``."""

    stem: ClassVar[str] = "bonus_terms"

    source: list[BonusTermsSource] = []
    cavern: list[BonusTermsCavern] = []
