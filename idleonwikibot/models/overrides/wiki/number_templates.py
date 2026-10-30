"""The rows of ``overrides/wiki/number_templates``, typed."""

from __future__ import annotations

from typing import ClassVar

from pydantic import Field

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class NumberTemplatesField(OverrideRow):
    """A row of ``[[field]]``."""

    name: str
    repository: str
    template: str
    from_: str = Field(..., alias='from')


class NumberTemplatesFile(OverrideFile):
    """``overrides/wiki/number_templates``."""

    stem: ClassVar[str] = "number_templates"

    field: list[NumberTemplatesField] = []
