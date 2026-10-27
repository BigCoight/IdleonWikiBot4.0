"""The Cove's upgrades."""

from __future__ import annotations

from idleonwikibot.models.world_5.the_caverns.cove.cove_upgrade import CoveUpgrade
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.game_lists.rando_listo2_repo import RandoListo2Repo

#: The `RandoListo2` entries, by their names in
#: `overrides/tables/randolisto2.toml`.
NAMES, DESCRIPTIONS = "cove_upgrade_names", "cove_upgrade_desc"
BONUSES, COST_BASES = "cove_upgrade_bonus", "cove_upgrade_cost_base"

#: Upgrades on each page of the Cove screen (``_GenINFO[270]`` picks the page).
PER_PAGE = section_column(12)


class CoveUpgradeRepo(Repository[CoveUpgrade]):
    """`RandoListo2[11..14]`, keyed by the upgrade's position.

    The four lists share one index. An upgrade a shorter list does not reach is
    reported and left out rather than published with a field missing.
    """

    sections = ("RandoListo2",)
    place = Place("The Caverns", "Cove")

    rando: RandoListo2Repo

    def build(self) -> None:
        try:
            names, descriptions, bonuses, costs = (
                self.rando.elements(name)
                for name in (NAMES, DESCRIPTIONS, BONUSES, COST_BASES)
            )
        except KeyError as error:
            self.version.problem(
                f"RandoListo2 has no entry named {error}, so no Cove upgrade can "
                f"be read"
            )
            return
        for index, name in enumerate(names):
            try:
                upgrade = CoveUpgrade.model_validate(
                    {
                        "index": index,
                        "page": index // PER_PAGE,
                        "name": name,
                        "description": descriptions[index],
                        "bonus_per_level": bonuses[index],
                        "cost_base": costs[index],
                    }
                )
            except (ValueError, IndexError) as error:
                self.version.problem(f"RandoListo2 Cove upgrade {index}: {error}")
                continue
            self.add(str(index), upgrade)
