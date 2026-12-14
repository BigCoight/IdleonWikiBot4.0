"""``Module:JellySlots/data.json``: where the Jelly Operation's slots come from.

`JellyFreeSlotRepo` holds the slots open at the start and those each of the first
obstructions opens once removed, `JellyPlotRepo` the plots the player buys, each a
block of the board. Every slot is numbered along the board's rows, 18 to a row.
"""

from __future__ import annotations

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_7.jelly_operation.jelly_free_slot_repo import (
    JellyFreeSlotRepo,
)
from idleonwikibot.repos.world_7.jelly_operation.jelly_plot_repo import JellyPlotRepo


class JellySlots(Subject):
    """The slots open without a purchase, and the plots a purchase opens."""

    place = Place("Jelly Operation")

    free = Table(
        JellyFreeSlotRepo, key="number", caption="Slots opened for free",
        columns=[
            col.plain("Source", "source"),
            col.amount("Obstruction", "number"),
            col.list_of("Slots", "slots", col.plain(), sep=", "),
        ],
    )
    plots = Table(
        JellyPlotRepo, key="number", caption="Plots", form="table",
        columns=[
            col.amount("Plot", "number"),
            col.amount("Across", "across"),
            col.amount("Down", "down"),
            col.amount("First slot", "first_slot"),
        ],
    )
