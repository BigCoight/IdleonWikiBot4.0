"""The rows of ``overrides/wiki/hidden_caps``, typed."""

from __future__ import annotations

from enum import StrEnum
from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class Limit(StrEnum):
    """What a note's figure is."""

    #: How much of the bonus counts, in the bonus's own units.
    Bonus = "bonus"
    #: The cap as the code writes it.
    Cap = "cap"
    #: The cap as a percentage: the share the code holds, or what a floor leaves off the whole.
    Percent = "percent"
    #: The multiplier it makes with the 1 the code adds (``1 + min(4, bonus)`` stops at 5x).
    Times = "times"


class HiddenCapNoted(OverrideRow):
    """A row of ``[[noted]]``: a bonus whose page says where it stops."""

    repository: str
    key: str
    slot: int | None = None
    cap: float
    limit: Limit = Limit.Bonus
    unit: str = "%"
    #: What stops, where it is not the bonus alone (``Mastery``).
    about: str = ""
    #: Whether the note says the level the bonus stops at.
    level: bool = False
    #: The bonuses the code reads there that add nothing toward the cap.
    without: list[str] = []
    #: The most the limit is raised to, itself a cap of the build.
    raised_to: float | None = None
    #: How the bonus passes the cap, where the rows alone do not say it does.
    reach: str = ""
    #: What the code reads there, where no row of the stats answers for it (``TempestWeaponXtraPowerChance``).
    reads: str = ""


class HiddenCapLeft(OverrideRow):
    """A row of ``[[left]]``: a cap a bonus passes that no page notes, and why."""

    repository: str
    key: str
    why: str


class HiddenCapsFile(OverrideFile):
    """``overrides/wiki/hidden_caps``."""

    stem: ClassVar[str] = "hidden_caps"

    noted: list[HiddenCapNoted] = []
    left: list[HiddenCapLeft] = []
