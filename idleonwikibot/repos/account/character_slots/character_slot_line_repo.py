"""The character slots' levels as two lines: the family level each opens at, and the average
character level that is."""

from __future__ import annotations

import math

from idleonwikibot.models.account.character_slots.character_slot_line import (
    CharacterSlotLine,
    SlotLevel,
    SlotLine,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.character_slots.character_slot_repo import (
    CharacterSlotRepo,
)


class CharacterSlotLineRepo(Repository[CharacterSlotLine]):
    """The total line, then the average line, keyed by `SlotLine`.

    Slot *n* (from 1) opens once the family's levels sum to its total; the *n - 1* characters made
    before it then average that total over themselves, rounded up. The first slot has none before it.
    """

    place = Place("Character Slots", plumbing=True)

    slots: CharacterSlotRepo

    def build(self) -> None:
        needed = [one.family_level_required for one in self.slots.as_list]
        self.add(SlotLine.TOTAL, CharacterSlotLine(key=SlotLine.TOTAL, levels=[SlotLevel(value=one) for one in needed]))
        averages = [SlotLevel(value=_average(level, made)) for made, level in enumerate(needed)]
        self.add(SlotLine.AVERAGE, CharacterSlotLine(key=SlotLine.AVERAGE, levels=averages))


def _average(level: int | None, made: int) -> int | None:
    """``level`` over the ``made`` characters before the slot, rounded up; None with none or no level."""
    if level is None or made == 0:
        return None
    return math.ceil(level / made)
