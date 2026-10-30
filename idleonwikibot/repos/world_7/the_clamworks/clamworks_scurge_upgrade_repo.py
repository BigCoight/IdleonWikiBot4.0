"""The Clamworks' Scurgeworks upgrades."""

from __future__ import annotations

from idleonwikibot.core.logic.run_rule import RuleRefused
from idleonwikibot.facts.world_7.luminous_menagerie.menagerie_rules import MENAGERIE_RULES
from idleonwikibot.facts.world_7.the_clamworks.clam_cost_rule import CLAM_COST_RULE
from idleonwikibot.facts.world_7.the_clamworks.clamworks_names import CLAMWORKS_NAMES
from idleonwikibot.models._core.plain_values import Texts, number_of, values_by_position
from idleonwikibot.models.world_7.the_clamworks.clamworks_scurge_upgrade import (
    ClamworksScurgeUpgrade,
)
from idleonwikibot.overrides.constants import bot_parameter, pending, section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_7.the_clamworks.clamworks_upgrade_repo import (
    DESCRIPTIONS,
    PER_LEVEL,
)

#: The Pearl page's upgrades come first in the lists; the Scurgeworks page's follow them.
PAGE = section_column(9)
#: The Scurgeworks page's number in ``Clam_Cost``'s second input.
SCURGE_PAGE = bot_parameter(1, why="an argument or range the bot chooses when it runs the game's rule or samples a table")
#: ``ScurgeUpg_LvREQ`` lists one more level than there are upgrades: a sentinel the screen never reaches.
SENTINEL = pending(9999)


class ClamworksScurgeUpgradeRepo(Repository[ClamworksScurgeUpgrade]):
    """``Spelunky[27]`` and ``[28]`` from entry 9, the screen's names and the rules for cost and level.

    The cost is what ``Clam_Cost`` returns on the Scurgeworks page, and the Scurge
    level an upgrade opens at is ``ScurgeUpg_LvREQ``. A build before the Scurgeworks has none.
    """

    sections = ("Spelunky",)
    spelunky_lists = Section(Texts, "Spelunky")
    place = Place("The Clamworks")

    def build(self) -> None:
        section = values_by_position(self.spelunky_lists)
        if len(section) <= PER_LEVEL:
            return
        said, per_level = section[DESCRIPTIONS][PAGE:], section[PER_LEVEL][PAGE:]
        names = list(fact.names)[PAGE:] if (fact := self.fact(CLAMWORKS_NAMES)) else []
        costs, levels = self.rules(CLAM_COST_RULE), self.rules(MENAGERIE_RULES)
        if not said or costs is None or levels is None or "ScurgeUpg_LvREQ" not in levels:
            return
        if len(said) != len(per_level):
            self.version.problem(
                f"Spelunky[{DESCRIPTIONS}] and [{PER_LEVEL}] hold {len(section[DESCRIPTIONS])} and "
                f"{len(section[PER_LEVEL])} values; the Scurgeworks page reads the {min(len(said), len(per_level))} "
                "that both have"
            )
        for index in range(min(len(said), len(per_level))):
            try:
                upgrade = ClamworksScurgeUpgrade(
                    index=index,
                    name=names[index] if index < len(names) else None,
                    description=said[index],
                    bonus_per_level=number_of(per_level[index]),
                    cost=costs["Clam_Cost"].run(index, SCURGE_PAGE),
                    level_required=round(levels["ScurgeUpg_LvREQ"].run(index, 0)),
                )
            except (ValueError, RuleRefused) as error:
                self.refused(f"Scurgeworks upgrade {index}", error)
                continue
            self.add(str(index), upgrade)
