"""The rows of ``overrides/names/text_effect``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class TextEffectRow(OverrideRow):
    """A row of ``[[row]]``."""

    repository: str
    key: str
    text: str
    kind: str
    why: str
    page: str | None = None


class TextEffectFile(OverrideFile):
    """``overrides/names/text_effect``."""

    stem: ClassVar[str] = "text_effect"

    row: list[TextEffectRow] = []
