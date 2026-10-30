"""The rows of ``overrides/names/logic_ids``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class LogicIdsResolver(OverrideRow):
    """A row of ``[[resolver]]``."""

    call: str
    arg: int
    section: str
    kind: str
    column: int | None = None
    names_from: str | None = None
    names_field: str | None = None
    selector: str | None = None
    offset_list: str | None = None


class LogicIdsFile(OverrideFile):
    """``overrides/names/logic_ids``."""

    stem: ClassVar[str] = "logic_ids"

    resolver: list[LogicIdsResolver] = []
