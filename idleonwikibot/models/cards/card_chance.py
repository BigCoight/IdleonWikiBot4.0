"""A card's chance as a card list shows it."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Numeric


class CardChance(Model):
    """A card's chance: its drop chance (`CardDropChance`) where a drop gives one; else the best
    chance of the card's other sources (a card pack, an event box); a source that gives the card
    every time where there is one, which wins over a chance; else none, with the source it comes from.
    """

    #: One in ``1 / chance``; 1 where the source gives the card every time; none where no source
    #: states a chance.
    chance: Numeric | None = None
    #: The kind of source (`SourceKind`) the chance or the card comes from; empty for the card's own monster.
    kind: str = ""
    #: The source's reference, as the item's sources list keys it; empty for the card's own monster.
    source: str = ""

    class Meta:
        #: The source a card list names beside the chance.
        show = ("source",)

    def render(self) -> str:
        return f"{self.chance} ({self.kind} {self.source})" if self.kind else f"{self.chance}"
