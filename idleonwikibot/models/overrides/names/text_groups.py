"""The rows of ``overrides/names/text_groups``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class EventRead(OverrideRow):
    """A row of ``[[group.event]]``: what an event does with a member's rule that no stat formula shows."""

    member: str
    #: The stat the event reads beside the member's rule, which so reaches it; empty where the event keeps
    #: the rule's gain from having any effect.
    reached_by: str = ""
    #: The event's code, as the logic pages write it.
    code: str


class TextGroup(OverrideRow):
    """A row of ``[[group]]``: words a bonus's text names several stats by, and those stats' rules."""

    name: str
    #: The words, as a pattern found in the text whatever its case.
    says: str
    #: Words that make the text name something else.
    but: str = ""
    #: The words a text leaves a member out by, after "except", by member.
    named: dict[str, str] = {}
    event: list[EventRead] = []
    members: list[str]
    #: Stats that exist to feed the group's members: a row read only there is short where the stat is.
    through: list[str] = []
    evidence: str


class TextGroupsFile(OverrideFile):
    """``overrides/names/text_groups``."""

    stem: ClassVar[str] = "text_groups"

    group: list[TextGroup] = []
