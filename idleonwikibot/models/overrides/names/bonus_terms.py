"""The rows of ``overrides/names/bonus_terms``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class BonusTermsSource(OverrideRow):
    """A row of ``[[source]]``."""

    call: str | None = None
    key: int | list[int] | None = None
    slot: int | None = None
    slot_from: int | None = None
    repository: str
    match: str
    text: str | None = None
    evidence: str
    via_repository: str | None = None
    via_match: str | None = None
    via_value: str | None = None
    normalise: str | None = None
    where: str | None = None
    dispatch: str | None = None
    prefix: str | None = None
    table: str | None = None
    save: str | None = None
    key_min: int | None = None
    key_max: int | None = None
    key_prefix: str | None = None
    key_times: int | None = None
    key_offset: int | None = None
    descends: bool | None = None
    key_divisor: int | None = None
    rule: str | None = None


class BonusTermsWorking(OverrideRow):
    """A row of ``[[working]]``."""

    call: str | None = None
    reason: str
    table: str | None = None
    rule: str | None = None


class BonusTermsCavern(OverrideRow):
    """A row of ``[[cavern]]``."""

    index: int
    name: str
    evidence: str


class BonusTermsTotal(OverrideRow):
    """A row of ``[[total]]``."""

    rule: str
    repository: str
    field: str
    label: str
    where: str
    evidence: str


class BonusTermsFile(OverrideFile):
    """``overrides/names/bonus_terms``."""

    stem: ClassVar[str] = "bonus_terms"

    source: list[BonusTermsSource] = []
    working: list[BonusTermsWorking] = []
    cavern: list[BonusTermsCavern] = []
    total: list[BonusTermsTotal] = []
