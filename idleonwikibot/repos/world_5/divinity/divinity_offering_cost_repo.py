"""Divinity's offering costs, run from the game's own rules."""

from __future__ import annotations

from typing import Any

from idleonwikibot.facts._core.rules import GameRule, RuleRefused
from idleonwikibot.facts.world_5.divinity.divinity_rules import DIVINITY_RULES
from idleonwikibot.models.plumbing.server.server_documents import VARS
from idleonwikibot.models.world_5.divinity.divinity_offering_cost import (
    DivinityOfferingCost,
)
from idleonwikibot.overrides.constants import bot_parameter, section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.server.server_var_repo import ServerVarRepo

COST, ODDS = "OfferingCost", "OfferingOdds"

#: The server variable the cost reads past the second divine.
SERVER_VAR = "DivCostAfter3"

#: The divines pleased the table holds: the wiki's range. The rule has no ceiling.
PLEASED = bot_parameter(range(0, 51), why="an argument or range the bot chooses when it runs the game's rule or samples a table")

#: The offering tiers: ``OfferingOdds`` tests tiers 0 to 4 and answers the
#: last arm for any other.
TIERS = bot_parameter(range(6), why="an argument or range the bot chooses when it runs the game's rule or samples a table")

#: Where the rule reads the divines pleased, and where it reads an offering's
#: tier: ``Divinity[t + 26]`` for the offering in slot ``t``.
PLEASED_SLOT = section_column(25)
TIER_SLOT = section_column(26)
SLOTS = bot_parameter(40, why="an argument or range the bot chooses when it runs the game's rule or samples a table")


class DivinityOfferingCostRepo(Repository[DivinityOfferingCost]):
    """``Divinity("OfferingCost")`` per divines pleased and tier, keyed by the divines pleased.

    **The cost past the second divine reads the server's ``DivCostAfter3``,**
    through `ServerVarRepo`, so the server's section is one this repository
    needs: a build extracted without a server pass has no rows. One whose
    server holds no such variable has none past the second divine, and says so.
    """

    sections = (VARS,)
    place = Place("Divinity", plumbing=True)

    server: ServerVarRepo

    def build(self) -> None:
        rules = self.rules(DIVINITY_RULES)
        if rules is None:
            return
        after = self.server.get(SERVER_VAR)
        for pleased in PLEASED:
            if after is None and pleased > 2:
                self.version.problem(
                    f"{type(self).__name__}: no server variable {SERVER_VAR}, which the "
                    f"cost past the second divine reads"
                )
                return
            try:
                odds = [self._odds(rules[ODDS], pleased, tier) for tier in TIERS]
                costs = [
                    self._cost(rules, pleased, tier, after.value if after else None)
                    for tier in TIERS
                ]
            except RuleRefused as error:
                self.refused(f"{DIVINITY_RULES.name}", error)
                return
            row = DivinityOfferingCost(divines_pleased=pleased, odds=odds, costs=costs)
            self.add(str(pleased), row)

    @staticmethod
    def _divinity(pleased: int, tier: int) -> list[int]:
        slots = [0] * SLOTS
        slots[PLEASED_SLOT], slots[TIER_SLOT] = pleased, tier
        return slots

    def _odds(self, rule: GameRule, pleased: int, tier: int) -> float:
        return rule.run(0, 0, bindings={"Divinity": self._divinity(pleased, tier)})

    def _cost(self, rules: dict[str, GameRule], pleased: int, tier: int, after: Any) -> float:
        divinity = self._divinity(pleased, tier)
        bindings: dict[str, Any] = {
            "Divinity": divinity,
            "DNSM": {"h": {}},
            f"server.{SERVER_VAR}": after,
            "Divinity(...)": lambda _key, slot, _unused: rules[ODDS].run(
                slot, 0, bindings={"Divinity": divinity}
            ),
        }
        return rules[COST].run(0, 0, bindings=bindings)
