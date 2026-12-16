"""LaboratoryRules: the Laboratory's constants: jewels, the board, bubble picks and the rotation."""

from __future__ import annotations

from idleonwikibot.models._core.types import Count
from idleonwikibot.models.world_4.laboratory.jewel_rules import JewelRules
from idleonwikibot.models.world_4.laboratory.lab_board import LabRing
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_4.laboratory.jewel_rules_facts import JewelRulesFacts
from idleonwikibot.repos.world_4.laboratory.lab_board_facts import LabBoardFacts
from idleonwikibot.repos.world_4.laboratory.lab_bubble_levels_record_facts import (
    LabBubbleLevelsRecordFacts,
)
from idleonwikibot.repos.world_4.laboratory.lab_rotation_facts import LabRotationFacts

#: The one row's key: the primary's.
KEY = "jewels"


class LaboratoryRulesRow(JewelRules):
    """The Laboratory's constants in one row: jewels, the board, bubble picks and the rotation."""

    node_ranges: dict[str, Count] | None = None
    jewel_ranges: dict[str, Count] | None = None
    base_range: Count | None = None
    ring: LabRing | None = None
    node_frame: Count | None = None
    node_inset: Count | None = None
    jewel_offset: Count | None = None
    background_y: Count | None = None
    prism_y: Count | None = None
    least_bubbles: int | None = None
    most_bubbles: int | None = None
    first_bubbles: int | None = None
    wide_bubbles: int | None = None
    wide_chance: float | None = None
    bubble_node: int | None = None
    least_level: int | None = None
    below_level: float | None = None
    week_seconds: Count | None = None
    roll_scale: Count | None = None
    slot_seeds: list[Count] | None = None
    chip_one_short: Count | None = None
    slot_step: Count | None = None
    reroll_step: Count | None = None
    reroll_attempts: Count | None = None
    always_from: Count | None = None
    always_to: Count | None = None
    bling_from: Count | None = None
    bling_to: Count | None = None
    bling: Count | None = None
    swap_by: Count | None = None
    swap_least: Count | None = None

    class Meta:
        hide = ("slot_seeds", "slot_step")


class LaboratoryRules(Combined[LaboratoryRulesRow]):
    """The Laboratory's constants: jewels, the board, bubble picks and the rotation. One row, under the primary's key."""

    primary = JewelRulesFacts
    place = Place("Laboratory", plumbing=True)
    joins = (
        Join(LabBoardFacts, key=KEY),
        Join(LabBubbleLevelsRecordFacts, key=KEY, rename={"node": "bubble_node"}),
        Join(LabRotationFacts, key=KEY),
    )
