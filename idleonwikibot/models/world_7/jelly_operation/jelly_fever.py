"""One of the Jelly Operator's fevers."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText


class JellyFever(Model):
    """An effect the Feverizer's Fever Inducer lasts a whole operation with.

    The player picks one, ``Research[7][13]``, among the first *L*, *L* being
    the Feverizer's level; the screen shows the next only while the pick is
    below ``L - 1``. ``FeverBonus`` pays the picked fever's bonus and nothing
    for the others.
    """

    index: Count
    name: DisplayText
    #: The screen's lines, drawn one under the other. The first fever's opens
    #: with a ``{`` the screen draws as it stands and fills with nothing.
    effect: list[str]

    class Meta:
        match_on = "index"
        title = "name"
        hide = ("index",)

    def render(self) -> str:
        return str(self.name)
