"""Ninja equipment."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.world6.ninja_item import SHORT_ROW, NinjaItem
from idleonwikibot.repos.base import Repository


class NinjaItemRepo(Repository[NinjaItem]):
    """`NjEQ`, keyed by the internal name the game also names its picture with.

    The section is a mapping rather than a list, and its keys are the ids the
    save and the rest of the ninja code hold, so they are read rather than
    counted.

    **Rows come five or six columns wide.** A five-wide row is padded to six so
    that its last column reads ``None``; anything shorter is refused by the
    model, because a row narrower than five has lost a column the game used to
    ship rather than one it never had.
    """

    sections = ("NjEQ",)
    category = "Worlds/6"

    def build(self) -> None:
        rows: Any = self.section()
        if not isinstance(rows, dict):
            self.version.problem(
                f"NjEQ is a {type(rows).__name__}, not the id-to-row mapping "
                f"this repository reads"
            )
            return
        for key, raw in rows.items():
            row = list(raw)
            if len(row) == SHORT_ROW:
                row.append(None)
            try:
                item = NinjaItem.from_row(row, internal_name=str(key))
            except ValueError as error:
                self.version.problem(f"NjEQ[{key}]: {error}")
                continue
            self.add(str(key), item)
