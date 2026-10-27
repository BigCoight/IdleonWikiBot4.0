"""TournamentDivision."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class TournamentDivision(Model):
    """One tournament division, by its place from the lowest."""

    #: The division's place, from 0 for the lowest.
    index: Count
    #: The division's name.
    name: str

    class Meta:
        hide = ("index",)
