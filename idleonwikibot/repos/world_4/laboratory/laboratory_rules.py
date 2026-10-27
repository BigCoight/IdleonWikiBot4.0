"""LaboratoryRules: the Laboratory's constants: jewels, the board, bubble picks and the rotation."""

from __future__ import annotations

from idleonwikibot.facts.world4.jewel_rules import JEWEL_RULES
from idleonwikibot.facts.world4.lab_board import LAB_BOARD
from idleonwikibot.facts.world4.lab_bubble_levels import LAB_BUBBLE_LEVELS
from idleonwikibot.facts.world4.lab_rotation import LAB_ROTATION
from idleonwikibot.models.world_4.laboratory.jewel_rules import JewelRules
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos._core.published import published

#: The one row's key: the primary's.
KEY = "jewels"


class LaboratoryRules(Combined[JewelRules]):
    """The Laboratory's constants: jewels, the board, bubble picks and the rotation. One row, under the primary's key."""

    primary = published(JEWEL_RULES)
    joins = (
        Join(published(LAB_BOARD), key=KEY),
        Join(published(LAB_BUBBLE_LEVELS), key=KEY, rename={"node": "bubble_node"}),
        Join(published(LAB_ROTATION), key=KEY),
    )
