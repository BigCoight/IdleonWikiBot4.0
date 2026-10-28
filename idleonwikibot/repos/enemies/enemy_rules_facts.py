"""The ``enemy_rules`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.enemies.enemy_rules import ENEMY_RULES
from idleonwikibot.models.enemies.enemy_rules import EnemyRules
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class EnemyRulesFacts(OneRowFacts[EnemyRules]):
    """``enemy_rules``, published as one row, ``enemies``: the damage a monster deals, crystal and
    player-scaled monster stats, the ninja-hat drops, and drops handed over by code.
    """

    source_fact = ENEMY_RULES
    key = "enemies"
    place = Place("Enemies")
