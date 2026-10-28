"""How the Justice monument picks its next case, from the screen's code."""

from __future__ import annotations

from idleonwikibot.facts.world_5.the_caverns.monuments.justice_rules import JUSTICE_RULES
from idleonwikibot.models.world_5.the_caverns.monuments.justice_rule import JusticeRule
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: The one row.
ONLY = "rules"


class JusticeRuleFacts(Repository[JusticeRule]):
    """One row, ``rules``, from the ``justice_rules`` code fact.

    A build extracted before the fact existed holds nothing here.
    """

    place = Place("The Caverns", "Monuments")

    def build(self) -> None:
        found = self.fact(JUSTICE_RULES)
        if found is None:
            return
        self.add(ONLY, JusticeRule.model_validate({"letters": found.letters, "every": found.every, "picks": found.picks,
                                                   "redraws": found.redraws, "changes": found.changes}))
