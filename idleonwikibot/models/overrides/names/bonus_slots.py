"""The rows of ``overrides/names/bonus_slots``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class BonusSlot(OverrideRow):
    """A row of ``[[slot]]``: where a loaded account holds the level of one kind of bonus."""

    #: The short name a case writes it by.
    name: str
    #: The repositories whose rows it holds.
    repositories: list[str] = []
    #: The place among the game's attributes. ``#`` is the first number a case gives, ``##`` the second.
    path: list[str | int]
    #: What the place holds with the bonus, where it is not a level the case gives.
    on: int | str | None = None
    off: int | str = 0
    #: The place holds the letters of the owned rows: ``each`` letter stands for its row's number.
    letters: bool = False
    evidence: str


class BonusSlotsFile(OverrideFile):
    """``overrides/names/bonus_slots``."""

    stem: ClassVar[str] = "bonus_slots"

    slot: list[BonusSlot] = []
