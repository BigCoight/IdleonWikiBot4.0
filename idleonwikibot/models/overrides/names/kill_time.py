"""The rows of ``overrides/names/kill_time``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class KillTimeSpend(OverrideRow):
    """A row of ``[[spend]]``."""

    afk: str
    code: str
    name: str
    word: str | None = None


class KillTimeCaller(OverrideRow):
    """A row of ``[[caller]]``."""

    code: str
    name: str


class KillTimeFile(OverrideFile):
    """``overrides/names/kill_time``."""

    stem: ClassVar[str] = "kill_time"

    spend: list[KillTimeSpend] = []
    caller: list[KillTimeCaller] = []
