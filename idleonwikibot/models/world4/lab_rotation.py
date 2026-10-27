"""Which chips and jewel the Laboratory's Chip Repository sells each week."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class LabRotation(Model):
    """The Chip Repository's weekly roll.

    The week is ``floor(server time / week_seconds)``. Slot ``s`` (chip 1, chip 2,
    jewel) seeds the game's random draw with ``week + slot_seeds[s]`` and takes
    ``floor(roll_scale * draw)`` modulo its pool: chip 1 every chip but the last
    ``chip_one_short``, chip 2 every chip, the jewel every jewel. A roll equal to
    the week before's is drawn again with seed ``week + slot_step * s +
    reroll_step * n`` (``n`` from 1, at most ``reroll_attempts`` times) until it
    differs from the week before's and the week after's first rolls.

    Then an index from ``always_from`` to ``always_to`` becomes ``max(swap_least,
    index - swap_by)`` for everyone, and one from ``bling_from`` to ``bling_to``
    does so unless the Jade Emporium upgrade ``bling`` is bought.
    """

    week_seconds: Count
    roll_scale: Count
    #: The added seed of each slot's first roll, chip 1 first.
    slot_seeds: list[Count]
    chip_one_short: Count
    slot_step: Count
    reroll_step: Count
    reroll_attempts: Count
    always_from: Count
    always_to: Count
    bling_from: Count
    bling_to: Count
    #: The Jade Emporium upgrade's number in the game's code (``EmporiumBonus``).
    bling: Count
    swap_by: Count
    swap_least: Count

    class Meta:
        hide = ("slot_seeds", "slot_step")
