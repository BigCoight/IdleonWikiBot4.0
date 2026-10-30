"""The rows of ``overrides/tables/written_questions``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class WrittenQuestionsQuestion(OverrideRow):
    """A row of ``[[question]]``."""

    about: str
    ask: str
    known: str
    underived: str


class WrittenQuestionsFile(OverrideFile):
    """``overrides/tables/written_questions``."""

    stem: ClassVar[str] = "written_questions"

    question: list[WrittenQuestionsQuestion] = []
