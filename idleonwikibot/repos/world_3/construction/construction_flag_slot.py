"""ConstructionFlagSlot: each flag slot with the requirement ``FlagReqs`` stores for it."""

from __future__ import annotations

from idleonwikibot.models._core.types import Numeric
from idleonwikibot.models.world_3.construction.construction_flag_slot import (
    ConstructionFlagSlot as ConstructionFlagSlotModel,
)
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos.world_3.construction.construction_flag_requirement_repo import (
    ConstructionFlagRequirementRepo,
)
from idleonwikibot.repos.world_3.construction.construction_flag_slot_repo import (
    ConstructionFlagSlotRepo,
)


class ConstructionFlagSlotRow(ConstructionFlagSlotModel):
    """A ConstructionFlagSlot row joined with ConstructionFlagRequirementRepo."""

    stored_requirement: Numeric | None = None


class ConstructionFlagSlot(Combined[ConstructionFlagSlotRow]):
    """Each slot, keyed by slot. ``requirement`` is the one the screen shows (the ``FlagReq`` rule's);
    ``stored_requirement`` is the number ``FlagReqs`` holds, which the rule multiplies. The tiny
    columns' slots have no stored one."""

    row = ConstructionFlagSlotRow

    primary = ConstructionFlagSlotRepo
    joins = (Join(ConstructionFlagRequirementRepo, drop=("slot",), rename={"requirement": "stored_requirement"}),)
