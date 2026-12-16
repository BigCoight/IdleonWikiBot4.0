"""The rows of ``overrides/wiki/accepted_problems``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class AcceptedProblemsProblem(OverrideRow):
    """An entry of ``problem``."""

    repository: str
    message: str
    why: str


class AcceptedProblemsFile(OverrideFile):
    """``overrides/wiki/accepted_problems``."""

    stem: ClassVar[str] = "accepted_problems"

    problem: list[AcceptedProblemsProblem] = []
