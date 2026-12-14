"""``Module:JellySlots/data.json``: where the Jelly Operation's slots come from.

`JellySlotSourceView` holds each thing that lets the player buy a plot, by its name,
`JellyFreeSlotRepo` the slots open at the start and those each of the first
obstructions opens once removed, `JellyPlotRepo` the plots the player buys, each a
block of the board. Every slot is numbered along the board's rows, 18 to a row.
``Module:JellySlots`` lays them out.
"""

from __future__ import annotations

from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_7.jelly_operation.jelly_free_slot_repo import (
    JellyFreeSlotRepo,
)
from idleonwikibot.repos.world_7.jelly_operation.jelly_plot_repo import JellyPlotRepo
from idleonwikibot.repos.world_7.jelly_operation.jelly_slot_source_view import (
    JellySlotSourceView,
)


class JellySlots(Subject):
    """Where slots come from: purchases, slots opened for free, and the plots a purchase opens."""

    place = Place("Jelly Operation")

    sources = Table(JellySlotSourceView, key="title", fields=("kind", "how", "each", "per", "cap", "picture"),
                    optional_pictures=("picture",))
    free = Table(JellyFreeSlotRepo, key="number", fields=("source", "slots"))
    plots = Table(JellyPlotRepo, key="number", fields=("across", "down", "first_slot"))
