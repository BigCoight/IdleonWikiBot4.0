"""What each kind of Tiny Cog gives at each tier, run from the game's rule."""

from __future__ import annotations

from idleonwikibot.models.world3.tiny_cog_bonus import TinyCogBonus
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact
from idleonwikibot.repos.code_rules import RuleRefused, game_rules

FACT, RULE = "tiny_cog_bonus", "SmallCogBonus"
#: The record of how a Tiny Cog is rolled: how many kinds and tiers there are.
ROLL = "tiny_cog_roll"


class TinyCogBonusRepo(Repository[TinyCogBonus]):
    """One row per kind and tier, keyed ``kind:tier``, every tier the roll can give."""

    sections = (FACTS,)
    category = "Worlds/3"

    def build(self) -> None:
        rules, fact, roll = game_rules(self, FACT), code_fact(self, FACT), code_fact(self, ROLL)
        if rules is None or fact is None or roll is None:
            return
        labels = list(fact["labels"])
        for kind in range(int(roll["kinds"])):
            for tier in range(int(roll["tierCap"]) + 1):
                try:
                    bonus = rules[RULE].run(kind, tier)
                except RuleRefused as error:
                    self.version.problem(f"{FACT}: {error}")
                    return
                row = TinyCogBonus(kind=kind, tier=tier, bonus=bonus, label=labels[kind] if kind < len(labels) else "")
                self.add(row.key, row)
