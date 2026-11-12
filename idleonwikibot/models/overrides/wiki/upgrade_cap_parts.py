"""The rows of ``overrides/wiki/upgrade_cap_parts``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class UpgradeCapPartsPart(OverrideRow):
    """A row of ``[[part]]``."""

    upgrade: str
    cap: float
    words: str
    percent: bool = False


class UpgradeCapPartsFile(OverrideFile):
    """``overrides/wiki/upgrade_cap_parts``."""

    stem: ClassVar[str] = "upgrade_cap_parts"

    part: list[UpgradeCapPartsPart] = []
