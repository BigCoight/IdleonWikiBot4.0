"""The companion banners' food tiers, run from the game's own rules."""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.arithmetic import real
from idleonwikibot.core.extract.evaluated import Evaluated
from idleonwikibot.core.logic.run_rule import run_rule
from idleonwikibot.facts._core.rules import RuleRefused
from idleonwikibot.facts.account.pets.companion_food import COMPANION_FOOD
from idleonwikibot.models.account.pets.companion_food import CompanionFood
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.code_rules import least_whole
from idleonwikibot.repos._core.places import Place

#: The banner option, and the screen's tier for each banner, as the rules read them.
SCREEN = 'PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577")._GenINFO'
BANNERS = {"legacy": (1, 160, range(5)), "other": (0, 194, range(4))}

#: The most boxes searched for a Legacy tier.
MOST_BOXES = bot_parameter(10_000, why="a bound, step or probe of the bot's own search, not a value of the game")


class CompanionFoodFacts(Repository[CompanionFood]):
    """One row per banner and tier, keyed ``banner:tier``.

    The tiers are the ones the cost rule's chains name: five for Legacy, four
    for the other banner.
    """
    place = Place("Pets")

    def build(self) -> None:
        found = self.fact(COMPANION_FOOD)
        if found is None:
            return
        rules = {key: rule.expression for key, rule in found.rules.items()}
        for banner, (option, slot, tiers) in BANNERS.items():
            for tier in tiers:
                try:
                    row = self._row(rules, banner, option, slot, tier)
                except (RuleRefused, ValueError) as error:
                    self.refused(f"{COMPANION_FOOD.name} {banner} {tier}", error)
                    return
                self.add(f"{banner}:{tier}", row)

    def _row(self, rules: dict[str, str], banner: str, option: int, slot: int, tier: int) -> CompanionFood:
        screen: dict[str, Evaluated] = {"OptionsListAccount": {351: option}, f"{SCREEN}[{slot}]": tier}
        cost = real(run_rule(rules["cost"], bindings=screen))
        odds = str(run_rule(rules["odds"], bindings=screen))
        legacy = option == 1
        boxes = None
        if legacy:
            boxes = least_whole(lambda opened: _progress(rules["progress"], option, opened, 0)[0] >= tier, 0, MOST_BOXES)
        _tier, goal = _progress(rules["progress"], option, boxes or 0, tier)
        return CompanionFood(
            banner=banner,
            tier=tier,
            cost=cost,
            multiplier=float(odds) if legacy else None,
            band_odds=[] if legacy else [float(one) for one in odds.split(",")],
            boxes_to_reach=boxes,
            goal=goal,
        )


def _progress(rule: str, option: int, opened: int, tier: int) -> tuple[int, int]:
    """(Legacy's tier, the goal) the screen's progress rule sets."""
    screen: dict[str, Any] = {"_DN1": 0, "_GenINFO": {"194": tier}}
    run_rule(
        rule,
        bindings={
            "this": screen,
            "OptionsListAccount": {351: option},
            "engine.getTotalBoxesOpened()": opened,
            "engine.getCompanionGuarantee(0)": 0,
            "engine.getCompanionGuarantee(202)": 0,
            "engine.getCompanionGuarantee(203)": 0,
            "engine.getCompanionGuarantee(204)": 0,
        },
    )
    return int(screen["_GenINFO"].get("160", -1)), int(screen["_GenINFO"]["159"])
