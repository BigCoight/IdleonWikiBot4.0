"""One of the Dawg Den's amplifiers."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class DenAmplifier(Model):
    """An amplifier of the Dawg Den: its name and what it does.

    ``HolesInfo``'s ``DenAmplifiers`` is read two entries at a time, name then description. ``{`` in the
    description is where the game writes the amount.
    """

    #: The pair's position, from 0.
    index: Count
    name: DisplayText = column(0)
    description: DisplayText = column(1)

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return str(self.name)


class AmplifierRow(DenAmplifier):
    """An amplifier with its most levels (``AmpStoneMAX``) and the formula filling its text's ``{``."""

    max_level: Numeric | None = None
    formula: str | None = None
