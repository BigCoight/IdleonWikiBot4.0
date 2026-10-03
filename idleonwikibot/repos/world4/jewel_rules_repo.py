"""Which mainframe node multiplies the Laboratory's jewels, from the game's code."""

from __future__ import annotations

from idleonwikibot.models.world4.jewel_rules import JewelRules
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

FACT = "jewel_rules"

#: The one row.
ONLY = "jewels"


class JewelRulesRepo(Repository[JewelRules]):
    """One row, ``jewels``, from the ``jewel_rules`` code fact."""

    sections = (FACTS,)
    category = "Worlds/4"

    def build(self) -> None:
        fact = code_fact(self, FACT)
        if fact is not None:
            self.add(ONLY, JewelRules(**fact))
