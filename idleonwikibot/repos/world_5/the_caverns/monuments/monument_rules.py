"""MonumentRules: the Monuments' constants: Justice's rules and Bravery's overflow names."""

from __future__ import annotations

from idleonwikibot.models._core.types import Count
from idleonwikibot.models.world_5.the_caverns.monuments.justice_rule import JusticeRule
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_5.the_caverns.monuments.bravery_overflow_name_facts import (
    BraveryOverflowNameFacts,
)
from idleonwikibot.repos.world_5.the_caverns.monuments.justice_rule_facts import (
    JusticeRuleFacts,
)

#: The one row's key: the primary's.
KEY = "rules"


class MonumentRulesRow(JusticeRule):
    """The Monuments' constants in one row: Justice's rules and Bravery's overflow names."""

    prefix: str | None = None
    names_list: Count | None = None


class MonumentRules(Combined[MonumentRulesRow]):
    """The Monuments' constants: Justice's rules and Bravery's overflow names. One row, under the primary's key."""

    primary = JusticeRuleFacts
    place = Place("The Caverns", "Monuments", plumbing=True)
    joins = (
        Join(BraveryOverflowNameFacts, key=KEY),
    )
