"""Post office box upgrades."""

from __future__ import annotations

from idleonwikibot.models._core.common.scaling import Scaling
from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_2.post_office.post_office_box import PostOfficeBox
from idleonwikibot.models.world_2.post_office.post_office_upgrade import PostOfficeUpgrade
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.overrides.constants.world_2.post_office import UPGRADES
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place

KEY_OFFSET = section_column(16)
INVESTMENT_OFFSET = section_column(12)
MAX_LEVEL_COLUMN = section_column(15)


class PostOfficeBoxUpgradeRepo(Repository[PostOfficeBox]):
    upgrade_rows = Section(Texts, "PostOffUpgradeInfo")
    place = Place("Post Office")

    def build(self) -> None:
        for index, upgrade in self.upgrade_rows.items():
            row = upgrade.values
            if len(row) <= KEY_OFFSET + UPGRADES - 1:
                self.version.problem(
                    f"PostOffUpgradeInfo row {index}: only {len(row)} columns"
                )
                continue
            try:
                box = PostOfficeBox.model_validate({
                    "name": row[0],
                    "max_level": row[MAX_LEVEL_COLUMN],
                    "bonuses": [
                        PostOfficeUpgrade.model_validate({
                            "bonus": row[slot * 4 + 4],
                            "scaling": Scaling.model_validate({
                                "x1": row[slot * 4 + 1],
                                "x2": row[slot * 4 + 2],
                                "func": str(row[slot * 4 + 3]),
                            }),
                            "bonus_key": row[KEY_OFFSET + slot],
                            # The first upgrade needs no prior investment.
                            "investment_req": 0
                            if slot == 0
                            else row[INVESTMENT_OFFSET + slot],
                        })
                        for slot in range(UPGRADES)
                    ],
                })
            except ValueError as error:
                self.version.problem(f"PostOffUpgradeInfo row {index}: {error}")
                continue
            self.add(box.name, box)
