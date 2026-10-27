"""One of the jars of the Underground Overgrowth."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText


class JarType(Model):
    """A jar: what it holds, and the bar the production screen draws for it.

    `HolesInfo[65]` and `[66]` by position. ``{`` in the description is where
    the game writes the chance. **A jar's name is not in the game's data**, and
    its cost is ``JarNewJar_Cost``, a formula in code.
    """

    #: The position, from 0; the jar's type as `Holes[25]` stores it.
    index: Count
    description: DisplayText
    #: `HolesInfo[66]`: the production bar's picture is
    #: ``PetTerritoryBar<bar_image>``.
    bar_image: Count

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return str(self.description)
