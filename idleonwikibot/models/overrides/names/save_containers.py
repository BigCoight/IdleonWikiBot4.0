"""The rows of ``overrides/names/save_containers``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class SaveContainersContainer(OverrideRow):
    """A row of ``[[container]]``."""

    name: str
    verdict: str
    evidence: str


class SaveContainersFile(OverrideFile):
    """``overrides/names/save_containers``."""

    stem: ClassVar[str] = "save_containers"

    container: list[SaveContainersContainer] = []
