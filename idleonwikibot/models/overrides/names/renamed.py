"""The rows of ``overrides/names/renamed``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile


class RenamedFile(OverrideFile):
    """``overrides/names/renamed``."""

    stem: ClassVar[str] = "renamed"

    repositories: dict[str, str] = {}
    stored: dict[str, str] = {}
    fields: dict[str, dict[str, str | dict[str, str]]] = {}
