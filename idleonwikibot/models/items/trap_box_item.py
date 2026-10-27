"""Trap boxes."""

from __future__ import annotations

from typing import Self

from idleonwikibot.models._core.definition import ItemDefinition
from idleonwikibot.models.items.tool_item import ToolItem
from idleonwikibot.models.world_3.trapping.trap_box import TrapBox


class TrapBoxItem(ToolItem):
    """A trap, which is a trapping tool that carries its own yield ladder.

    The ladder is not in the item's own entry. It is looked up by the item's id,
    which counts from 1 while `TrappingTrapBoxRepo` counts from 0 -- the offset is the
    repository's to apply, so this just receives the ladder it was given.
    """

    trap_box: TrapBox

    @classmethod
    def from_definition(
        cls, definition: ItemDefinition, trap_box: TrapBox | None = None
    ) -> Self:
        """Build a trap.

        Raises:
            ValueError: If no ladder was supplied. A trap with no yields is not
                a trap, and publishing an empty one would read as a trap that
                catches nothing.
        """
        if trap_box is None:
            raise ValueError(
                f"{definition.detail.internal_name!r} is a trap with no entry "
                f"in TrapBoxInfo"
            )
        return cls(**ToolItem.from_definition(definition).model_dump(),
                   trap_box=trap_box)
