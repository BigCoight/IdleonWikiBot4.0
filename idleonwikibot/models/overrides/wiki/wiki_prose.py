"""The rows of ``overrides/wiki/wiki_prose``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class WikiProseNpcQuests(OverrideRow):
    """A row of ``[[npc.quests]]``."""

    name: str
    notes: str


class WikiProseNpc(OverrideRow):
    """A row of ``[[npc]]``."""

    name: str
    notes: str | None = None
    quests: list[WikiProseNpcQuests] = []


class WikiProseItem(OverrideRow):
    """A row of ``[[item]]``."""

    name: str
    notes: str | None = None


class WikiProseEnemy(OverrideRow):
    """A row of ``[[enemy]]``."""

    name: str
    notes: str | None = None


class WikiProseFile(OverrideFile):
    """``overrides/wiki/wiki_prose``."""

    stem: ClassVar[str] = "wiki_prose"

    npc: list[WikiProseNpc] = []
    item: list[WikiProseItem] = []
    enemy: list[WikiProseEnemy] = []
