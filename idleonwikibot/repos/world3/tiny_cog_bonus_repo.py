"""What each kind of Tiny Cog gives at each tier, run from the game's rule."""

from __future__ import annotations

from idleonwikibot.facts.rules import RuleRefused
from idleonwikibot.facts.world3.tiny_cog_bonus import TINY_COG_BONUS
from idleonwikibot.facts.world3.tiny_cog_roll import TINY_COG_ROLL
from idleonwikibot.models.world3.tiny_cog_bonus import TinyCogBonus
from idleonwikibot.repos.base import Repository

FACT, RULE = "tiny_cog_bonus", "SmallCogBonus"
#: The record of how a Tiny Cog is rolled: how many kinds and tiers there are.
ROLL = "tiny_cog_roll"


class TinyCogBonusRepo(Repository[TinyCogBonus]):
    """One row per kind and tier, keyed ``kind:tier``, every tier the roll can give."""
    category = "Worlds/3"

    def build(self) -> None:
        rules, fact, roll = self.rules(TINY_COG_BONUS), self.fact(TINY_COG_BONUS), self.fact(TINY_COG_ROLL)
        if rules is None or fact is None or roll is None:
            return
        labels = list(fact.labels)
        for kind in range(int(roll.kinds)):
            for tier in range(int(roll.tier_cap) + 1):
                try:
                    bonus = rules[RULE].run(kind, tier)
                except RuleRefused as error:
                    self.version.problem(f"{FACT}: {error}")
                    return
                row = TinyCogBonus(kind=kind, tier=tier, bonus=bonus, label=labels[kind] if kind < len(labels) else "")
                self.add(row.key, row)
