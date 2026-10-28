"""The name of a Bravery foe past its list, from ``Bravery_EnemyName``."""

from __future__ import annotations

from idleonwikibot.facts.world_5.the_caverns.monuments.bravery_overflow_name import (
    BRAVERY_OVERFLOW_NAME,
)
from idleonwikibot.models.world_5.the_caverns.monuments.bravery_overflow_name import (
    BraveryOverflowName,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class BraveryOverflowNameFacts(Repository[BraveryOverflowName]):
    """``_customblocks.bravery_overflow_name``, one row keyed ``overflow``."""
    place = Place("The Caverns", "Monuments")

    def build(self) -> None:
        found = self.fact(BRAVERY_OVERFLOW_NAME)
        if found is None:
            return
        self.add("overflow", BraveryOverflowName(prefix=found.prefix, names_list=found.list_))
