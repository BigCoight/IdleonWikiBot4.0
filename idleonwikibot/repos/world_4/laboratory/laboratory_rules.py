"""LaboratoryRules: the Laboratory's constants: jewels, the board, bubble picks and the rotation."""

from __future__ import annotations

from idleonwikibot.models.world_4.laboratory.jewel_rules import JewelRules
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos.world_4.laboratory.jewel_rules_facts import JewelRulesFacts
from idleonwikibot.repos.world_4.laboratory.lab_board_facts import LabBoardFacts
from idleonwikibot.repos.world_4.laboratory.lab_bubble_levels_record_facts import (
    LabBubbleLevelsRecordFacts,
)
from idleonwikibot.repos.world_4.laboratory.lab_rotation_facts import LabRotationFacts

#: The one row's key: the primary's.
KEY = "jewels"


class LaboratoryRules(Combined[JewelRules]):
    """The Laboratory's constants: jewels, the board, bubble picks and the rotation. One row, under the primary's key."""

    primary = JewelRulesFacts
    joins = (
        Join(LabBoardFacts, key=KEY),
        Join(LabBubbleLevelsRecordFacts, key=KEY, rename={"node": "bubble_node"}),
        Join(LabRotationFacts, key=KEY),
    )
