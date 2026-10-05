"""The name of a Bravery foe past its list, from ``Bravery_EnemyName``."""

from __future__ import annotations

from idleonwikibot.models.world5.hole.bravery_overflow_name import BraveryOverflowName
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

FACT = "bravery_overflow_name"


class BraveryOverflowNameRepo(Repository[BraveryOverflowName]):
    """``_customblocks.bravery_overflow_name``, one row keyed ``overflow``."""

    sections = (FACTS,)
    category = "Worlds/5/Hole"

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        self.add("overflow", BraveryOverflowName(prefix=found["prefix"], names_list=found["list"]))
