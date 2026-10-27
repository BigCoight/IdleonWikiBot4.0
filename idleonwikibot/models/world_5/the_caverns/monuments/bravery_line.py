"""A line the Bravery monument's hero says when a run ends."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText


class BraveryLine(Model):
    """One line of the Bravery monument's story, at the end of a run.

    `HolesInfo[35]` is said when the run is lost (``randomInt(0, 9)``) and
    `HolesInfo[36]` when it is fled (``randomInt(0, 18)``, so the twentieth
    line is never drawn).
    """

    #: ``defeat`` for `HolesInfo[35]`, ``fled`` for `HolesInfo[36]`.
    kind: str
    #: The position in its list, from 0.
    index: Count
    text: DisplayText

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return str(self.text)
