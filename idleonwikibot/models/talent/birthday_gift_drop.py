"""BirthdayGiftDrop."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Numeric


class BirthdayGiftDrop(Model):
    """One item the It's Your Birthday! talent can drop, in the code's order.

    Its ``chance`` is its band's width of the draw; ``below`` the band's top
    (None for the last). Each gift drops ``double_times`` times at
    ``double_chance``, once otherwise.
    """

    item: str
    chance: Numeric
    below: Numeric | None
    double_chance: Numeric
    double_times: int
    #: The talent that casts it.
    talent: int
