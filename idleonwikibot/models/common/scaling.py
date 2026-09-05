"""One of the game's growth curves, and the two arguments it takes."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import MaybeNumeric


class Scaling(Model):
    """One of the two ways a talent's numbers grow with its level.

    A talent's description refers to these as *(Table 1)* and *(Table 2)*, and
    the game holds each as a function name and two coefficients. The functions
    are its own -- ``add``, ``decay``, ``intervalAdd``, ``bigBase`` -- and
    `models.formula` evaluates every one of them and can put one into English.

    **The coefficients have no name and are not meant to.** They are the two
    arguments of the function beside them, and what they mean depends on which
    function that is: `x2` is a rate under ``add`` and an interval under
    ``intervalAdd``. Naming them apart from their function would invent a
    meaning the game does not give them.
    """

    #: The game's own function name.
    func: str = ""
    x1: MaybeNumeric = None
    x2: MaybeNumeric = None

    def render(self) -> str:
        return f"{self.func}({self.x1}, {self.x2})"
