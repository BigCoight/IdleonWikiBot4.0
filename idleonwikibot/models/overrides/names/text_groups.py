"""The rows of ``overrides/names/text_groups``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class TextGroup(OverrideRow):
    """A row of ``[[group]]``: words a bonus's text names several stats by, and those stats' rules."""

    name: str
    #: The words, as a pattern found in the text whatever its case.
    says: str
    #: Words that make the text name something else.
    but: str = ""
    members: list[str]
    #: Stats that exist to feed the group's members: a row read only there is short where the stat is.
    through: list[str] = []
    evidence: str


class TextGroupsFile(OverrideFile):
    """``overrides/names/text_groups``."""

    stem: ClassVar[str] = "text_groups"

    group: list[TextGroup] = []
