"""One of the Dawg Den's amplifiers."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText


class DenAmplifier(Model):
    """An amplifier of the Dawg Den: its name and what it does.

    `HolesInfo[28]` is read two entries at a time, name then description.
    ``{`` in the description is where the game writes the amount. The score an
    amplifier level adds (``AmpMulti``) and its most levels (``AmpStoneMAX``)
    are literals in code and are not here.
    """

    #: The pair's position, from 0.
    index: Count
    name: DisplayText
    description: DisplayText

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return str(self.name)
