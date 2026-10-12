"""The star signs."""

from __future__ import annotations

from typing import Any

from idleonwikibot.facts.misc.star_sign_keys import STAR_SIGN_KEYS
from idleonwikibot.facts.misc.starting_star_signs import STARTING_STAR_SIGNS
from idleonwikibot.models.misc.star_sign import StarSign
from idleonwikibot.repos.base import Repository

#: `SSignInfoUI` columns: the sign's index, then where the interface draws it.
UI_INDEX, UI_X, UI_Y, UI_PREVIOUS, UI_COST = range(5)


class StarSignRepo(Repository[StarSign]):
    """`StarSigns` and `SSignInfoUI`, keyed by the sign's name.

    The two sections are joined on the index `SSignInfoUI` writes in its first
    column. Each sign's keys come from the `star_sign_keys` fact where the
    build has it; a build without it keeps empty keys. A linear search for each sign raises `StopIteration` on a sign with
    no interface row; here a missing row is reported and the sign keeps its
    bonuses.
    """

    sections = ("StarSigns", "SSignInfoUI")
    category = "Misc"
    facts_optional = True

    def build(self) -> None:
        placement = self._placement()
        rows = self._rows()
        found = self.fact(STAR_SIGN_KEYS)
        keys = found.signs if found is not None else {}
        starting = self.fact(STARTING_STAR_SIGNS)
        starts = set(starting.signs) if starting is not None else set()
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
                    keys=list(keys.get(str(index), [])),
                    starts_unlocked=str(row[0]) in starts,
                    x=ui[UI_X] if ui else 0,
                    y=ui[UI_Y] if ui else 0,
                    interface_row=rows.get(str(index)),
                    previous_required=ui[UI_PREVIOUS] if ui else 0,
                    cost=ui[UI_COST] if ui else 0,
                ),
            )

    def _rows(self) -> dict[str, int]:
        """Each sign's row in the interface, by the index the row names."""
        found: dict[str, int] = {}
        for row, entry in enumerate(self.section("SSignInfoUI")):
            found.setdefault(str(entry[UI_INDEX]), row)
        return found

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
