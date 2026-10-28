"""The ``vault_most_rule`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.plumbing.rules.max_level_rules import VAULT_MOST_RULE
from idleonwikibot.models._core.max_level_rules import VaultMost
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class VaultMostFacts(OneRowFacts[VaultMost]):
    """``vault_most_rule``, published as one row, ``vault_most_rule``: the levels an Event Shop item
    adds to the vault upgrades a list names.
    """

    source_fact = VAULT_MOST_RULE
    key = "vault_most_rule"
    place = Place("Rules")
