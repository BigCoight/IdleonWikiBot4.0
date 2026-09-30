"""The Jelly Operator's rules, read out of the game's code."""

from __future__ import annotations

from idleonwikibot.models.world7.jelly_rules import JellyRules
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import code_fact

#: What the record is filed under inside the section.
FACT = "jelly_rules"

#: The one row.
ONLY = "jelly"


class JellyRulesRepo(Repository[JellyRules]):
    """The Jelly Operator's constants: one row, ``jelly``, from the
    ``jelly_rules`` code fact.

    What each value means and what the game does with it is on
    :class:`JellyRules`: upgrade prices and Research levels, cell EXP and base
    stats, and the obstructions' HP, time limit and kill interval.

    A build extracted before the fact existed holds nothing here.
    """

    sections = ("_customblocks",)
    category = "Worlds/7"

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is not None:
            self.add(ONLY, JellyRules(**found))
