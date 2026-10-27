"""One frame a ship's level draws it with."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Flag


class SailingShipFrame(Model):
    """The frame ``Sailing("BoatFrame")`` draws a ship with, from the level that reaches it."""

    #: The frame's number, from 0.
    frame: Count
    #: The least ship level that draws this frame.
    level_from: Count
    #: Whether the frame is drawn only once Research grid square 105 is owned.
    needs_grid_square: Flag = False
    #: Whether it also needs the Menagerie unlock that adds the last frame.
    needs_menagerie_unlock: Flag = False

    class Meta:
        match_on = "frame"

    def render(self) -> str:
        return f"frame {self.frame}: level {self.level_from}"
