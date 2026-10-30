"""The rows of ``overrides/names/code_grants``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class CodeGrantsHandler(OverrideRow):
    """A row of ``[[handler]]``."""

    handler: str
    actor: str
    name: str
    publish_as: str | None = None
    reason: str


class CodeGrantsFile(OverrideFile):
    """``overrides/names/code_grants``."""

    stem: ClassVar[str] = "code_grants"

    handler: list[CodeGrantsHandler] = []
