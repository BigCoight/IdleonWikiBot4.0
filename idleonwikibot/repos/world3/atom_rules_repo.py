"""How many atoms the Atom Collider offers and how high each levels, from the game's code."""

from __future__ import annotations

from idleonwikibot.facts.world3.atom_rules import ATOM_RULES
from idleonwikibot.models.world3.atom_rules import AtomRules, AtomRuleSource
from idleonwikibot.repos.base import Repository

FACT = "atom_rules"

#: The one row.
ONLY = "atoms"


class AtomRulesRepo(Repository[AtomRules]):
    """One row, ``atoms``, from the ``atom_rules`` code fact."""
    category = "Worlds/3"

    def build(self) -> None:
        fact = self.fact(ATOM_RULES)
        if fact is None:
            return
        self.add(ONLY, AtomRules(
            available=fact.available,
            opens=[AtomRuleSource.model_validate(one) for one in fact.opens],
            max_base=fact.max_level.base,
            max_sources=[AtomRuleSource.model_validate(one) for one in fact.max_level.sources],
        ))
