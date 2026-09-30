"""Killroy Prime's damage bonus, run from the game's own rules."""

from __future__ import annotations

from idleonwikibot.models.misc.killroy_prime_step import KillroyPrimeStep
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS
from idleonwikibot.repos.code_rules import GameRule, RuleRefused, game_rules, least_whole

FACT, RULE, DAMAGE = "killroy_rule", "KillroyDMG", "damage"

#: The kills the table runs to: the wiki's first million. The rule has no ceiling.
MOST_KILLS = 1_000_000


class KillroyPrimeRepo(Repository[KillroyPrimeStep]):
    """One row per percent reached within ``MOST_KILLS``, keyed by the percent.

    The rule sums every Killroy kill (``KRbest``, over the monsters of
    ``DeathNoteMobs``) and turns the sum into a percent; the sum is bound.
    """

    sections = (FACTS,)
    category = "Misc"

    def build(self) -> None:
        rules = game_rules(self, FACT)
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
                    percent=percent, kills_required=kills, damage_percent=100 * damage
                )
                self.add(str(percent), row)
        except RuleRefused as error:
            self.version.problem(f"{FACT}: {error}")

    @staticmethod
    def _percent(rule: GameRule, kills: int) -> float:
        return rule.run(0, bindings={"DNSM": {"h": {"KilRoDmg": kills}}})
