"""The Equinox bar's fill requirement, run from the game's own rule."""

from __future__ import annotations

from idleonwikibot.facts._core.rules import RuleRefused
from idleonwikibot.facts.world_3.equinox.equinox_bar_rule import EQUINOX_BAR
from idleonwikibot.models.world_3.equinox.equinox_bar_step import EquinoxBarStep
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: The record, and the rule in it.
RULE = "BarFillReq"

#: The totals the table holds: the wiki's range. The rule has no ceiling.
LEVELS = bot_parameter(range(1, 11), why="an argument or range the bot chooses when it runs the game's rule or samples a table")


class EquinoxBarFacts(Repository[EquinoxBarStep]):
    """``Dreamstuff("BarFillReq")`` at each total of upgrade levels, keyed by the total.

    The branch sums ``Dream[2]`` to ``Dream[15]`` into ``DNSM.DreamDN1`` and
    returns a formula of the sum; the sum is what is bound here.
    """
    place = Place("Equinox")

    def build(self) -> None:
        rules = self.rules(EQUINOX_BAR)
        if rules is None:
            return
        for total in LEVELS:
            try:
                fill = rules[RULE].run(0, bindings={"DNSM": {"h": {"DreamDN1": total}}})
            except RuleRefused as error:
                self.refused(f"{EQUINOX_BAR.name}", error)
                return
            self.add(str(total), EquinoxBarStep(upgrade_levels=total, fill_required=fill))
