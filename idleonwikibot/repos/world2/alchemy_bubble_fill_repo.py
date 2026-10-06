"""What the bubble screen fills each cauldron bubble's ``$`` with, read out of the game's code."""

from __future__ import annotations

from idleonwikibot.facts.world2.alchemy_bubble_fills import ALCHEMY_BUBBLE_FILLS
from idleonwikibot.models.world2.alchemy_bubble_fill import AlchemyBubbleFill
from idleonwikibot.repos.base import Repository

#: What the record is filed under inside the section.
FACT = "alchemy_bubble_fills"


class AlchemyBubbleFillRepo(Repository[AlchemyBubbleFill]):
    """One row per bubble whose ``$`` the screen fills, keyed ``cauldron:position``.

    From the ``alchemy_bubble_fills`` code fact. A bubble with no row has no
    ``$`` the screen fills. A build extracted before the fact existed holds
    nothing here.
    """
    category = "Worlds/2"

    def build(self) -> None:
        found = self.fact(ALCHEMY_BUBBLE_FILLS)
        if found is None:
            return
        rows: dict[str, str | None] = dict(found.literals)
        rows.update(dict.fromkeys(found.from_save))
        for key, text in rows.items():
            cauldron, position = (int(one) for one in key.split(":"))
            self.add(key, AlchemyBubbleFill(cauldron=cauldron, position=position, text=text))
