"""Slots the Jelly Operation opens without a purchase."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class JellyFreeSlots(Model):
    """A group of slots open from the start, or opened by an obstruction removed.

    ``number`` is the obstruction's number from 1, as the obstructions are listed
    (the slots open once it is removed), and 0 for ``start``.
    ``slots`` are the board's slot numbers, numbered along rows
    ``JellySlotsRecord.plot_width`` wide.
    """

    source: str
    number: Count
    slots: list[int]

    class Meta:
        match_on = "number"
        title = "source"
        hide = ("number",)
        show = ("source",)

    def render(self) -> str:
        return self.source
