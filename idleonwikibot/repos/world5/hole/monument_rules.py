"""MonumentRules: the Monuments' constants: Justice's rules and Bravery's overflow names."""

from __future__ import annotations

from idleonwikibot.models.world5.hole.justice_rule import JusticeRule
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos.world5.hole.bravery_overflow_name_facts import (
    BraveryOverflowNameFacts,
)
from idleonwikibot.repos.world5.hole.justice_rule_facts import JusticeRuleFacts

#: The one row's key: the primary's.
KEY = "rules"


class MonumentRules(Combined[JusticeRule]):
    """The Monuments' constants: Justice's rules and Bravery's overflow names. One row, under the primary's key."""

    primary = JusticeRuleFacts
    joins = (
        Join(BraveryOverflowNameFacts, key=KEY),
    )
