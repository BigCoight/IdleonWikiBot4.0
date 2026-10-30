"""The rows of ``overrides/names/logic_inputs``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class LogicInputsInput(OverrideRow):
    """A row of ``[[input]]``."""

    rule: str
    input: str
    name: str
    verdict: str
    evidence: str
    confidence: float | None = None


class LogicInputsFile(OverrideFile):
    """``overrides/names/logic_inputs``."""

    stem: ClassVar[str] = "logic_inputs"

    input: list[LogicInputsInput] = []
