"""The Tome."""

from __future__ import annotations

from idleonwikibot.models.enums.tome_scaling import BY_INDEX
from idleonwikibot.models.misc.tome import Tome
from idleonwikibot.repos.base import Repository

#: Columns of a `Tome` row.
NAME, KEY_QUANTITY, SCALING, TOTAL_VALUE, DECIMAL_DISPLAY, DESCRIPTION = range(6)

#: The entry of `NinjaInfo` holding the order the interface lists tome lines in.
#: The game's own logic annotates it `isTomeUnlocked`.
UI_ORDER = 32


class TomeRepo(Repository[Tome]):
    """`Tome` and `NinjaInfo`, keyed by the line's name.

    121 lines, and `NinjaInfo[32]` is a 121-long permutation saying where each
    one appears in the interface. A line missing from that list is placed after
    every listed one rather than at zero, which is what 3.0 did and is the only
    part of its handling worth keeping verbatim.
    """

    sections = ("Tome", "NinjaInfo")
    category = "Misc"

    def build(self) -> None:
        order = self._ui_order()
        rows = self.section("Tome")
        for index, row in enumerate(rows):
            scaling = self._scaling(index, row[SCALING])
            if scaling is None:
                continue
            self.add(
                str(row[NAME]).replace("_", " ").strip(),
                Tome(
                    name=row[NAME],
                    key_quantity=row[KEY_QUANTITY],
                    scaling=scaling,
                    total_value=row[TOTAL_VALUE],
                    decimal_display=row[DECIMAL_DISPLAY],
                    description=row[DESCRIPTION],
                    ui_position=order.get(index, len(order) + index),
                ),
            )

    def _ui_order(self) -> dict[int, int]:
        """Tome line index to its place in the interface's order."""
        entry = self.section("NinjaInfo")[UI_ORDER]
        order: dict[int, int] = {}
        for position, line in enumerate(entry):
            try:
                order[int(line)] = position
            except (TypeError, ValueError):
                self.version.problem(
                    f"NinjaInfo[{UI_ORDER}] position {position} reads {line!r}, "
                    f"which is not a tome line index"
                )
        return order

    def _scaling(self, index: int, raw: object) -> str | None:
        """The scaling name for the game's number.

        Returns ``None`` when the number names no shape this knows, so the row is
        reported rather than published under a shape it may not have.
        """
        try:
            which = int(str(raw))
        except ValueError:
            which = -1
        if 0 <= which < len(BY_INDEX):
            return str(BY_INDEX[which])
        self.version.problem(
            f"Tome[{index}] has scaling type {raw!r}; this repository knows "
            f"{len(BY_INDEX)} ({', '.join(str(s) for s in BY_INDEX)})"
        )
        return None
