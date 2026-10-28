"""The ``pet_mart_rules`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.account.pet_mart.pet_mart_rules import (
    PET_MART_RULES,
    PetMartRulesRecord,
)
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class PetMartRulesRecordFacts(OneRowFacts[PetMartRulesRecord]):
    """``pet_mart_rules``, published as one row, ``rules``: the Pet Mart's discount badges, its slots
    and when Pet Mart+ opens.
    """

    source_fact = PET_MART_RULES
    key = "rules"
    place = Place("Pet Mart")
