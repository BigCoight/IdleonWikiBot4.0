"""Cooking's spices."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText


class CookingSpice(Model):
    """A spice and the Breeding territory that forages it.

    ``territory`` is the territory's row in the territory table and
    ``fight`` the name of its battle; the game names neither the spice nor the
    territory otherwise. ``meal`` is the meal the spice alone lets a table
    unlock.
    """

    index: Count
    territory: Count
    fight: DisplayText
    meal: Count

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return f"Spice {self.index}: {self.fight}"
