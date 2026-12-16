"""Gaming's Fertilizer upgrades by level, run from the game's own rules."""

from __future__ import annotations

from typing import Any

from idleonwikibot.facts._core.rules import GameRule, RuleRefused
from idleonwikibot.facts.world_5.gaming.gaming_rules import GAMING_RULES
from idleonwikibot.models.plumbing.server.server_documents import VARS
from idleonwikibot.models.world_5.gaming.gaming_fertilizer.gaming_fertilizer_level import (
    GamingFertilizerLevel,
)
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.code_rules import least_whole
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.server.server_var_repo import ServerVarRepo

COST = "FertilizerUpgCosts"

#: Each upgrade's effect rule, by its row in ``GamingUpgrades``.
EFFECTS = ("SproutValueBase", "SproutGrowthTime", "SproutCapacity")

#: The server variable Sprout Value's price reads.
SERVER_VAR = "GamingFertCostExpA"

#: The levels held for an upgrade with no cap: the rule has no ceiling, and
#: these are the levels a table and its calculator are checked over.
LEVELS = bot_parameter(500, why="an argument or range the bot chooses when it runs the game's rule or samples a table")

#: Everything but the level that the effects read, at none: no Palette, Acorn
#: Shop, Divinity or import bonus, no evolved plants, no Lava Sprouts bought,
#: and the account option ``OptionsListAccount[411]`` (which multiplies the
#: growth time by 100) off.
NO_BONUSES: dict[str, Any] = {
    "GamingStatType(...)": lambda *_: 0,
    "Divinity(...)": lambda *_: 0,
    "OptionsListAccount": {411: 0},
    "GamingSprout": {29: {1: 0}},
    "GemItemsPurchased": {133: 0},
}


class GamingFertilizerRepo(Repository[GamingFertilizerLevel]):
    """One row per upgrade and level, keyed ``<upgrade>:<level>``.

    The level owned is bound as ``Gaming[upgrade + 1]``, the save's slot. An
    upgrade whose effect stops rising (Sprout Capacity at 24 sprouts) holds
    levels up to the first that changes nothing more, and says so in
    ``max_level``; the others hold levels 0 to :data:`LEVELS`.

    **Sprout Value's price reads the server's ``GamingFertCostExpA``**, through
    `ServerVarRepo`; a build whose server reading lacks it has no rows, and
    says so.
    """

    sections = (VARS,)
    place = Place("Gaming", "Gaming Fertilizer", plumbing=True)

    server: ServerVarRepo

    def build(self) -> None:
        rules = self.rules(GAMING_RULES)
        if rules is None:
            return
        found = self.server.get(SERVER_VAR)
        if found is None:
            self.version.problem(f"{type(self).__name__}: no server variable {SERVER_VAR}, which a price reads")
            return
        server = {f"server.{SERVER_VAR}": found.value}
        for upgrade, effect in enumerate(EFFECTS):
            try:
                self._levels(upgrade, rules[COST], rules[effect], server)
            except (RuleRefused, KeyError, ValueError) as error:
                self.refused(f"{GAMING_RULES.name} {effect}", error)

    def _levels(self, upgrade: int, cost: GameRule, effect: GameRule, server: dict[str, Any]) -> None:
        """Every level of one upgrade, up to its cap or :data:`LEVELS`."""

        def at(rule: GameRule, level: int) -> float:
            return rule.run(upgrade, 0, bindings={**NO_BONUSES, **server, "Gaming": {upgrade + 1: level}})

        def stopped(level: int) -> bool:
            return at(effect, level + 1) == at(effect, level)

        top = least_whole(stopped, 0, LEVELS)
        for level in range(0, (top if top is not None else LEVELS) + 1):
            row = GamingFertilizerLevel(
                upgrade=upgrade, level=level, cost=at(cost, level), effect=at(effect, level), max_level=top
            )
            self.add(f"{upgrade}:{level}", row)
