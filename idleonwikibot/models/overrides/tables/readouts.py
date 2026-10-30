"""The rows of ``overrides/tables/readouts``, typed."""

from __future__ import annotations

from typing import ClassVar

from pydantic import Field

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class ReadoutsSectionReadout(OverrideRow):
    """A row of ``[[section.readout]]``."""

    column: int
    row: int
    named: str
    mark: str
    occurrence: int
    says: str | None = None
    from_: str = Field(..., alias='from')
    unsayable: str | None = None


class ReadoutsSectionReading(OverrideRow):
    """A row of ``[[section.reading]]``."""

    column: int | None = None
    mark: str
    presentation: str | None = None
    from_: str = Field(..., alias='from')
    covers: int
    unsayable: str | None = None
    not_a_mark: str | None = None
    index: int | None = None


class ReadoutsSection(OverrideRow):
    """A row of ``[[section]]``."""

    name: str
    name_column: int | None = None
    readout: list[ReadoutsSectionReadout] = []
    depth: int | None = None
    reading: list[ReadoutsSectionReading] = []
    transposed: bool | None = None


class ReadoutsFile(OverrideFile):
    """``overrides/tables/readouts``."""

    stem: ClassVar[str] = "readouts"

    section: list[ReadoutsSection] = []
