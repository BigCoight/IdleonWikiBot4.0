"""The rows of ``overrides/names/rule_directions``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile


class RuleDirectionsFile(OverrideFile):
    """``overrides/names/rule_directions``."""

    stem: ClassVar[str] = "rule_directions"

    lower_is_better: list[str] = []
