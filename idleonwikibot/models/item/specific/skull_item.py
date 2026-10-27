"""Worship skulls."""

from __future__ import annotations

from typing import Self

from idleonwikibot.models._core.definition import ItemDefinition
from idleonwikibot.models._core.types import Count
from idleonwikibot.models.item.specific.tool_item import ToolItem


class SkullItem(ToolItem):
    """A skull, which is a worship tool that also holds a charge.

    The charge is read out of the craft-level column. The game reuses that
    column here rather than adding one, so a skull's ``levelReqToCraft`` and its
    ``maxCharge`` are the same number by construction, not by coincidence.

    That column also holds a category label on items that are not crafted, in
    which case there is no charge to report. All twelve skulls in 1.19 carry a
    number, but ``null`` is what a labelled one would mean and 0 is not.
    """

    max_charge: Count | None = None

    @classmethod
    def from_definition(cls, definition: ItemDefinition) -> Self:
        tool = ToolItem.from_definition(definition)
        return cls(
            **tool.model_dump(),
            max_charge=definition.detail.level_req_to_craft,
        )
