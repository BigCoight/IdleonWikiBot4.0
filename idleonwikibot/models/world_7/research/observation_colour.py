"""The colour the Research screen tints an observation at one level."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class ObservationColour(Model):
    """An observation level's tint: its red, green and blue, 0 to 255."""

    level: int
    red: int
    green: int
    blue: int
    #: The colour every later level keeps: the last level that changes it.
    settled: bool = False
