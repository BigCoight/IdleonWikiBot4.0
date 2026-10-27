"""One chest a colosseum hands out, and the score it needs."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class ColosseumChest(Model):
    """A chest spawned when a colosseum ends with a score above :attr:`score`.

    The kinds are the game's monster names, ``ChestA`` to ``ChestC``; which
    reward each holds is the colosseum's drop table of that chest.
    """

    #: The colosseum's name, as `ColosseumRepo` keys it.
    colosseum: str
    chest: str
    #: Which of the kind's chests, from 0.
    order: Count
    #: The score to beat: the chest spawns above it, not at it.
    score: Numeric

    class Meta:
        match_on = "chest"
        hide = ("order",)

    def render(self) -> str:
        return f"{self.colosseum} {self.chest} {self.order}: over {self.score}"
