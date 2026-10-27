"""One fish of the Coral Reef, caged somewhere in World 7."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Count, Numeric


class CoralReefFish(Model):
    """A caged fish: where its cage is, and the POW that breaks it.

    Entry 19 of the composite ``Spelunky`` list, one comma-separated string per
    fish. Rescuing fish *i* unlocks row *i* of ``CoralReef``, so the index is
    also the coral it unlocks. The coral's name is in no list: the game draws
    corals only as pictures.

    The POW needed is ``pow_mantissa * 10 ** pow_exponent``. The game hands the
    product to the cage and names neither part; they are kept apart here because
    that is how the game stores them.

    **A map of 999 is a placeholder.** The game ships fish on map 999 for corals
    it has not finished; they stay in the ordered view, where the index still
    lines up with ``CoralReef``, and out of the keyed one.
    """

    #: The position in ``Spelunky[19]``, which is the ``CoralReef`` row the
    #: fish unlocks.
    index: Count
    #: Where the cage is drawn on its map.
    cage_x: Count = column(0)
    cage_y: Count = column(1)
    #: The map the cage is on, an index of ``MapDispName``.
    map_id: Count = column(2)
    pow_mantissa: Numeric = column(3)
    pow_exponent: Count = column(4)
    #: Where the fish is drawn, relative to its cage.
    fish_offset_x: Numeric = column(5)
    fish_offset_y: Numeric = column(6)

    class Meta:
        width = 7
        match_on = "index"
        hide = ("index", "map_id")

    def render(self) -> str:
        return f"{self.index}: map {self.map_id}"
