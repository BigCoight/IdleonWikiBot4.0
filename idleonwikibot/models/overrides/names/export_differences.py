"""The rows of ``overrides/names/export_differences``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class ExportDifferencesChangedEntryEntry(OverrideRow):
    """``changed.<key>.<key>``."""

    reason: str


class ExportDifferencesGoneEntryEntry(OverrideRow):
    """``gone.<key>.<key>``."""

    reason: str


class ExportDifferencesUnpairedEntry(OverrideRow):
    """``unpaired.<key>``."""

    reason: str


class ExportDifferencesFile(OverrideFile):
    """``overrides/names/export_differences``."""

    stem: ClassVar[str] = "export_differences"

    changed: dict[str, dict[str, ExportDifferencesChangedEntryEntry]] = {}
    gone: dict[str, dict[str, ExportDifferencesGoneEntryEntry]] = {}
    unpaired: dict[str, ExportDifferencesUnpairedEntry] = {}
