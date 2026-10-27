"""Worship's loose constants: what each prayer slot needs."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class WorshipRules(Model):
    """Worship's loose constants: what each prayer slot needs.

    One row, from entries of the game's ragged lists that belong to no table of
    their own.
    """

    #: The Wizard level that opens each prayer slot: the screen says "Reach Lv X on a Wizard to activate more". `None` where the game writes 999 or 9999, a slot no level opens.
    prayer_slot_levels: list[float | None]

    def render(self) -> str:
        return "WorshipRules"

    class Meta:
        show = ("prayer_slot_levels",)
