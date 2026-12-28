"""The rows of ``overrides/tables/ported_rules``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class PortedRulesRule(OverrideRow):
    """A row of ``[[rule]]``."""

    function: str
    rule: str
    texts: list[str]


class PortedRulesHandler(OverrideRow):
    """A row of ``[[handler]]``: a rule a screen's own code holds, by the handler's name."""

    handler: str
    texts: list[str]


class PortedRulesFile(OverrideFile):
    """``overrides/tables/ported_rules``."""

    stem: ClassVar[str] = "ported_rules"

    rule: list[PortedRulesRule] = []
    #: The rules of costs declared on models, which no code of the bot's copies.
    declared: list[PortedRulesRule] = []
    handler: list[PortedRulesHandler] = []
