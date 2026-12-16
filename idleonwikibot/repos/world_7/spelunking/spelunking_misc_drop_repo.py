"""What a broken Spelunking rock's misc drop gives, from the ``spelunking_misc_drops`` fact."""

from __future__ import annotations

from idleonwikibot.facts.world_7.spelunking.spelunking_misc_drops import (
    CHANCE_RULE,
    SPELUNKING_DROP_RULES,
    SPELUNKING_MISC_DROPS,
)
from idleonwikibot.models._core.rule_price import RuleFormula
from idleonwikibot.models.world_7.spelunking.misc_drop import SpelunkingMiscDrop
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_7.spelunking.spelunking_haul_repo import SpelunkingHaulRepo
from idleonwikibot.repos.world_7.spelunking.spelunking_shop.spelunking_upgrade_repo import (
    SpelunkingUpgradeRepo,
)


class SpelunkingMiscDropRepo(Repository[SpelunkingMiscDrop]):
    """Each haul the misc drop's chain picks, keyed by the haul's name (`SpelunkingMiscDrop`).

    A step's share is what the steps before it leave, times its own (a share of 1 or more takes all
    that is left); a step nothing reaches is left out. A step's letter is the haul at that index of
    `Spelunky`'s hauls (`SpelunkingHaulRepo`, positions from 1); the upgrade is the shop's at the fact's
    index. The chance rule's page input must read that same upgrade's bonus, or nothing is built.
    """

    sections = ()
    place = Place("Spelunking")

    hauls: SpelunkingHaulRepo
    upgrades: SpelunkingUpgradeRepo

    def build(self) -> None:
        drops, rule = self.fact(SPELUNKING_MISC_DROPS), self.rule(SPELUNKING_DROP_RULES, CHANCE_RULE)
        if drops is None or rule is None:
            return
        shops = [one for _key, one in self.upgrades.items()]
        if drops.upgrade >= len(shops) or f'Spelunk("ShopUpgBonus",{drops.upgrade},0)' not in rule.page_inputs.values():
            self.version.problem(f"SpelunkingMiscDropRepo: {CHANCE_RULE} reads no bonus of shop upgrade {drops.upgrade}")
            return
        chance = RuleFormula(fact=SPELUNKING_DROP_RULES.name, rule=CHANCE_RULE, arguments=[])
        left = 1.0
        for step in drops.steps:
            share, left = left * min(1.0, step.share), left * (1 - min(1.0, step.share))
            haul = next((one for _key, one in self.hauls.items() if one.position == step.letter + 1), None)
            if haul is None:
                self.version.problem(f"SpelunkingMiscDropRepo: Spelunky names no haul at {step.letter}")
                continue
            if share > 0:
                self.add(str(haul.name), SpelunkingMiscDrop(haul=str(haul.name), share=share,
                                                            upgrade=str(shops[drops.upgrade].name), chance=chance))
