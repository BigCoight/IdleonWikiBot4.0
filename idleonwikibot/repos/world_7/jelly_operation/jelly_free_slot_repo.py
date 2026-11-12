"""The slots the Jelly Operation opens without a purchase."""

from __future__ import annotations

from idleonwikibot.facts.world_7.jelly_operation.jelly_slots import JELLY_SLOTS
from idleonwikibot.models.world_7.jelly_operation.jelly_free_slots import JellyFreeSlots
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class JellyFreeSlotRepo(Repository[JellyFreeSlots]):
    """``start``, then each obstruction that opens slots, from ``jelly_slots``.

    A build extracted before the fact existed holds nothing here.
    """

    place = Place("Jelly Operation")

    def build(self) -> None:
        record = self.fact(JELLY_SLOTS)
        if record is None:
            return
        self.add(
            "start", JellyFreeSlots(source="start", number=0, slots=record.start_slots)
        )
        for after, slots in zip(record.tier_after, record.tier_slots, strict=True):
            self.add(
                f"obstruction {after + 1}",
                JellyFreeSlots(source="obstruction", number=after + 1, slots=slots),
            )
