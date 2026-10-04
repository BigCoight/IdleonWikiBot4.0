"""What the bubble screen fills each cauldron bubble's ``$`` with, read out of the game's code."""

from __future__ import annotations

from idleonwikibot.models.world2.alchemy_bubble_fill import AlchemyBubbleFill
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

#: What the record is filed under inside the section.
FACT = "alchemy_bubble_fills"


class AlchemyBubbleFillRepo(Repository[AlchemyBubbleFill]):
    """One row per bubble whose ``$`` the screen fills, keyed ``cauldron:position``.

    From the ``alchemy_bubble_fills`` code fact. A bubble with no row has no
    ``$`` the screen fills. A build extracted before the fact existed holds
    nothing here.
    """

    sections = (FACTS,)
    category = "Worlds/2"

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        rows: dict[str, str | None] = dict(found["literals"])
        rows.update(dict.fromkeys(found["from_save"]))
        for key, text in rows.items():
            cauldron, position = (int(one) for one in key.split(":"))
            self.add(key, AlchemyBubbleFill(cauldron=cauldron, position=position, text=text))
