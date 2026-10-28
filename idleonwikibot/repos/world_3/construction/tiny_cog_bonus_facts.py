"""What each kind of Tiny Cog gives at each tier, run from the game's rule."""

from __future__ import annotations

from idleonwikibot.facts._core.rules import RuleRefused
from idleonwikibot.facts.world_3.construction.tiny_cog_bonus import TINY_COG_BONUS
from idleonwikibot.facts.world_3.construction.tiny_cog_roll import TINY_COG_ROLL
from idleonwikibot.models.world_3.construction.tiny_cog_bonus import TinyCogBonus
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: The branch of ``_customBlock_ResearchStuff`` that is a Tiny Cog's bonus.
RULE = "SmallCogBonus"


class TinyCogBonusFacts(Repository[TinyCogBonus]):
    """One row per kind and tier, keyed ``kind:tier``, every tier the roll can give."""

    place = Place("Construction")

    def build(self) -> None:
        fact, roll = self.fact(TINY_COG_BONUS), self.fact(TINY_COG_ROLL)
        rule = self.rule(TINY_COG_BONUS, RULE)
        if fact is None or roll is None or rule is None:
            return
        for kind in range(roll.kinds):
            # With a Menagerie unlock that raises the cap (1.24 on), the tier above it too.
            for tier in range(roll.tier_cap + 1 + int(roll.cap_unlock is not None)):
                try:
                    bonus = rule.run(kind, tier)
                except RuleRefused as error:
                    self.refused(f"{TINY_COG_BONUS.name}", error)
                    return
                label = fact.labels[kind] if kind < len(fact.labels) else ""
                row = TinyCogBonus(kind=kind, tier=tier, bonus=bonus, label=label)
                self.add(row.key, row)
