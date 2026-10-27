"""One row of `Hints`."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model, column
from idleonwikibot.models._core.types import DisplayText


class Hint(Model):
    """One in game hint"""

    #: The row's position at level 1 of 2.
    world: int
    #: The row's position at level 2 of 2.
    num: int
    name: DisplayText = column(0)
    hint: DisplayText = column(1)

    class Meta:
        width = 2
