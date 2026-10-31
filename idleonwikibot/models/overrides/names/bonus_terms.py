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
    key: int | list[int] = 0
    key_min: int | None = None
    key_max: int | None = None
    key_offset: int = 0
    key_times: int = 1
    descends: bool = False
    key_divisor: int = 0
    key_prefix: str = ""
    slot: int | None = None
    slot_from: int = 0
    repository: str = ""
    match: str = "#position"
    text: str = ""
    via_repository: str = ""
    via_match: str = ""
    via_value: str = ""
    normalise: str = "same"
    where: str = ""
    rule: str = ""
    evidence: str = ""


class BonusTermsWorking(OverrideRow):
    """A row of ``[[working]]``: a term of a formula that is no bonus, and why."""

    call: str = ""
    table: str = ""
    save: str = ""
    dispatch: str = ""
    reason: str = ""


class BonusTermsTotal(OverrideRow):
    """A row of ``[[total]]``: a total the game sums over what is worn before a stat's rule reads it."""

    rule: str
    repository: str
    field: str
    label: str
    total: str = "TotalStatsDN"
    where: str = ""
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
    working: list[BonusTermsWorking] = []
    total: list[BonusTermsTotal] = []
    cavern: list[BonusTermsCavern] = []
