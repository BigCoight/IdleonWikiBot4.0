"""Every repository at Laboratory and its row model, for a subject's one import. Written by ``library``; a test fails when it is out of date."""

from __future__ import annotations

from idleonwikibot.models.world_4.laboratory.jewel_rules import JewelRules as JewelRules
from idleonwikibot.models.world_4.laboratory.lab_board import LabBoard as LabBoard
from idleonwikibot.models.world_4.laboratory.lab_board import LabBoardSpot as LabBoardSpot
from idleonwikibot.models.world_4.laboratory.lab_bonus import LabBonus as LabBonus
from idleonwikibot.models.world_4.laboratory.lab_chips.lab_chip import LabChip as LabChip
from idleonwikibot.models.world_4.laboratory.lab_jewels.lab_jewel import (
    LabJewel as LabJewel,
)
from idleonwikibot.models.world_4.laboratory.lab_rotation import (
    LabRotation as LabRotation,
)
from idleonwikibot.repos.world_4.laboratory.jewel_rules_facts import (
    JewelRulesFacts as JewelRulesFacts,
)
from idleonwikibot.repos.world_4.laboratory.lab_board_facts import (
    LabBoardFacts as LabBoardFacts,
)
from idleonwikibot.repos.world_4.laboratory.lab_board_repo import (
    LabBoardSpotRepo as LabBoardSpotRepo,
)
from idleonwikibot.repos.world_4.laboratory.lab_bonus_repo import (
    LabBonusRepo as LabBonusRepo,
)
from idleonwikibot.repos.world_4.laboratory.lab_bubble_levels_record_facts import (
    LabBubbleLevelsRecordFacts as LabBubbleLevelsRecordFacts,
)
from idleonwikibot.repos.world_4.laboratory.lab_chips.lab_chip_repo import (
    LabChipRepo as LabChipRepo,
)
from idleonwikibot.repos.world_4.laboratory.lab_jewels.lab_jewel_repo import (
    LabJewelRepo as LabJewelRepo,
)
from idleonwikibot.repos.world_4.laboratory.lab_rotation_facts import (
    LabRotationFacts as LabRotationFacts,
)
from idleonwikibot.repos.world_4.laboratory.laboratory_rules import (
    LaboratoryRules as LaboratoryRules,
)
