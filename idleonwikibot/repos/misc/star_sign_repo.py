"""The star signs."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.misc.star_sign import StarSign
from idleonwikibot.repos.base import Repository

#: `SSignInfoUI` columns: the sign's index, then where the interface draws it.
UI_INDEX, UI_X, UI_Y, UI_PREVIOUS, UI_COST = range(5)


class StarSignRepo(Repository[StarSign]):
    """`StarSigns` and `SSignInfoUI`, keyed by the sign's name.

    The two sections are joined on the index `SSignInfoUI` writes in its first
    column. 3.0 searched that section linearly for each sign and would have
    raised `StopIteration` on a sign with no interface row; here a missing row
    is reported and the sign keeps its bonuses.
    """

    sections = ("StarSigns", "SSignInfoUI")
    category = "Misc"

    def build(self) -> None:
        placement = self._placement()
        for index, row in enumerate(self.section("StarSigns")):
            ui = placement.get(str(index))
            if ui is None:
                self.version.problem(
                    f"StarSigns[{index}] ({row[0]!r}) has no SSignInfoUI row, so "
                    f"where the interface draws it is unknown"
                )
            self.add(
                str(row[0]).replace("_", " ").strip(),
                StarSign(
                    index=index,
                    name=row[0],
                    # `_` is the game's blank, and a sign with one bonus pads the
                    # other two slots with it.
                    bonuses=[str(v) for v in row[1:] if str(v) != "_"],
                    x=ui[UI_X] if ui else 0,
                    y=ui[UI_Y] if ui else 0,
                    previous_required=ui[UI_PREVIOUS] if ui else 0,
                    cost=ui[UI_COST] if ui else 0,
                ),
            )

    def _placement(self) -> dict[str, Any]:
        """Interface rows by the index they name, not by their position."""
        found: dict[str, Any] = {}
        for row in self.section("SSignInfoUI"):
            key = str(row[UI_INDEX])
            if key in found:
                self.version.problem(
                    f"SSignInfoUI names sign {key} more than once; keeping the first"
                )
                continue
            found[key] = row
        return found
