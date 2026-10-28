"""The ``boss_rules`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.enemies.bosses.boss_rules import BOSS_RULES
from idleonwikibot.models.enemies.bosses.boss_rules import BossRules
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class BossRulesFacts(OneRowFacts[BossRules]):
    """``boss_rules``, published as one row, ``bosses``: boss fight health, difficulties, damage rows
    and hits, the drops each kill rolls and splices, and world-boss spawns.
    """

    source_fact = BOSS_RULES
    key = "bosses"
    place = Place("Bosses")
