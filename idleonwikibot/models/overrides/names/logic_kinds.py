"""The rows of ``overrides/names/logic_kinds``, typed."""

from __future__ import annotations

from typing import ClassVar

from pydantic import Field

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class LogicKindsPresentation(OverrideRow):
    """A row of ``[[presentation]]``."""

    function: str
    is_: str = Field(..., alias='is')
    from_: str = Field(..., alias='from')


class LogicKindsFile(OverrideFile):
    """``overrides/names/logic_kinds``."""

    stem: ClassVar[str] = "logic_kinds"

    presentation: list[LogicKindsPresentation] = []
