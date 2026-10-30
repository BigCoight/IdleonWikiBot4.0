"""The rows of ``overrides/names/port_map``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class PortMapRenamedEntry(OverrideRow):
    """``renamed.<key>``."""

    to: str
    section: str
    evidence: str


class PortMapDroppedEntry(OverrideRow):
    """``dropped.<key>``."""

    reason: str
    evidence: str


class PortMapFile(OverrideFile):
    """``overrides/names/port_map``."""

    stem: ClassVar[str] = "port_map"

    renamed: dict[str, PortMapRenamedEntry] = {}
    dropped: dict[str, PortMapDroppedEntry] = {}
    note: dict[str, str] = {}
