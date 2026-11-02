"""The rows of ``overrides/wiki/event_editions``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class EventEditionsEdition(OverrideRow):
    """A row of ``[[edition]]``."""

    event: str
    year: int
    key: str
    build: str
    minigame: bool
    shop: bool
    boxes: list[str]
    quests: list[str] = []
    uses: list[str]
    idle: bool = False
    why: str


class EventEditionsCorrection(OverrideRow):
    """A row of ``[[correction]]``."""

    wrote: str
    item: str
    note: str
    evidence: str


class EventEditionsCurrency(OverrideRow):
    """A row of ``[[currency]]``."""

    slot: int
    name: str
    icon: str
    item: str | None = None
    evidence: str
    link: str | None = None


class EventEditionsFile(OverrideFile):
    """``overrides/wiki/event_editions``."""

    stem: ClassVar[str] = "event_editions"

    edition: list[EventEditionsEdition] = []
    correction: list[EventEditionsCorrection] = []
    currency: list[EventEditionsCurrency] = []
