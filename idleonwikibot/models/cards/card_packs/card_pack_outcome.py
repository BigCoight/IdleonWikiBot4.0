"""One outcome of one card of a card pack."""

from __future__ import annotations

from idleonwikibot.models._core.types import Count
from idleonwikibot.models.account.guild_bonuses.roll_outcome import RollOutcome


class CardPackOutcome(RollOutcome):
    """One card, and its border, a card pack's pass can roll.

    A pack rolls :attr:`passes` cards, each by the same code; a state test on
    the pass (``3!=s``) is how the code gives one pass its own roll.
    """

    pack: str
    passes: Count
