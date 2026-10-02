"""How many atoms the Atom Collider offers and how high each levels, from the game's code."""

from __future__ import annotations

from idleonwikibot.models.world3.atom_rules import AtomRules, AtomRuleSource
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

FACT = "atom_rules"

#: The one row.
ONLY = "atoms"


class AtomRulesRepo(Repository[AtomRules]):
    """One row, ``atoms``, from the ``atom_rules`` code fact."""

    sections = (FACTS,)
    category = "Worlds/3"

    def build(self) -> None:
        fact = code_fact(self, FACT)
        if fact is None:
            return
        self.add(ONLY, AtomRules(
            available=fact["available"],
            opens=[AtomRuleSource(**one) for one in fact["opens"]],
            max_base=fact["maxLevel"]["base"],
            max_sources=[AtomRuleSource(**one) for one in fact["maxLevel"]["sources"]],
        ))
