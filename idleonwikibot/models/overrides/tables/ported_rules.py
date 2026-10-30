"""The rows of ``overrides/tables/ported_rules``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class PortedRulesRule(OverrideRow):
    """A row of ``[[rule]]``."""

    function: str
    rule: str
    texts: list[str]


class PortedRulesFile(OverrideFile):
    """``overrides/tables/ported_rules``."""

    stem: ClassVar[str] = "ported_rules"

    rule: list[PortedRulesRule] = []
