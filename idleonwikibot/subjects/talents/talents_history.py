"""The talents' History: each class's tab on its class's article, the rest on Special Talents."""

from __future__ import annotations

from collections.abc import Mapping
from typing import ClassVar

from idleonwikibot.core.wiki.history.subject import Claim, HistorySubject


class ClassHistory(HistorySubject):
    """Every class's article: its talent tab. A basics tab is the first of each of its subclasses, so it is its class's."""

    kind = "class"
    claims: ClassVar[Mapping[str, Claim]] = {"TalentTreeRepo": Claim(unless="special", titles={
        "RAGE BASICS": "Warrior", "CALM BASICS": "Archer", "SAVVY BASICS": "Mage"})}


class TalentsHistory(HistorySubject):
    """What the Talents system keeps (the special tabs) is drawn on Special Talents."""

    system = "Talents"
    article = "Special Talents"
