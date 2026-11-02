"""Killroy Prime's damage bonus, run from the game's own rules."""

from __future__ import annotations

from idleonwikibot.facts._core.rules import GameRule, RuleRefused
from idleonwikibot.facts.world_2.killroy.killroy_rule import KILLROY_RULE
from idleonwikibot.models._core.units import Percent
from idleonwikibot.models.world_2.killroy.killroy_prime_step import KillroyPrimeStep
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.code_rules import least_whole
from idleonwikibot.repos._core.places import Place

RULE, DAMAGE = "KillroyDMG", "damage"

#: The kills the table runs to: the wiki's first million. The rule has no ceiling.
MOST_KILLS = bot_parameter(1_000_000, why="a bound, step or probe of the bot's own search, not a value of the game")


class KillroyPrimeFacts(Repository[KillroyPrimeStep]):
    """One row per percent reached within ``MOST_KILLS``, keyed by the percent.

    The rule sums every Killroy kill (``KRbest``, over the monsters of
    ``DeathNoteMobs``) and turns the sum into a percent; the sum is bound.
    """
    place = Place("Killroy")

    def build(self) -> None:
        rules = self.rules(KILLROY_RULE)
        if rules is None:
            return
        try:
            most = int(self._percent(rules[RULE], MOST_KILLS))
            for percent in range(0, most + 1):

                def reaches(kills: int, percent: int = percent) -> bool:
                    return self._percent(rules[RULE], kills) >= percent

                def killroy(*_arguments: object, percent: int = percent) -> int:
                    return percent

                kills = least_whole(reaches, 0, MOST_KILLS)
                if kills is None:
                    continue
                damage = rules[DAMAGE].run(bindings={"RiftStuff(...)": killroy})
                row = KillroyPrimeStep(
                    percent=percent, kills_required=kills, damage_percent=Percent.of_fraction(damage)
                )
                self.add(str(percent), row)
        except RuleRefused as error:
            self.refused(f"{KILLROY_RULE.name}", error)

    @staticmethod
    def _percent(rule: GameRule, kills: int) -> float:
        return rule.run(0, bindings={"DNSM": {"h": {"KilRoDmg": kills}}})
