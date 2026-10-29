"""The star signs."""

from __future__ import annotations

from typing import Any

from idleonwikibot.facts.world_1.star_signs.star_sign_drops import STAR_SIGN_DROPS
from idleonwikibot.facts.world_1.star_signs.star_sign_keys import STAR_SIGN_KEYS
from idleonwikibot.facts.world_1.star_signs.starting_star_signs import STARTING_STAR_SIGNS
from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_1.star_signs.star_sign import StarSign
from idleonwikibot.models.world_1.star_signs.star_sign_interface import StarSignInterface
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place

#: `SSignInfoUI` columns: the sign's index, then where the interface draws it.


class StarSignRepo(Repository[StarSign]):
    """`StarSigns` and `SSignInfoUI`, keyed by the sign's name.

    The two sections are joined on the index `SSignInfoUI` writes in its first
    column. Each sign's keys come from the `star_sign_keys` fact where the
    build has it; a build without it keeps empty keys. A linear search for each sign raises `StopIteration` on a sign with
    no interface row; here a missing row is reported and the sign keeps its
    bonuses.
    """

    signs = Section(Texts, "StarSigns")
    interface = Section(StarSignInterface, "SSignInfoUI")
    place = Place("Star Signs")
    facts_optional = True

    def build(self) -> None:
        placement = self._placement()
        rows = self._rows()
        found = self.fact(STAR_SIGN_KEYS)
        keys = found.signs if found is not None else {}
        starting = self.fact(STARTING_STAR_SIGNS)
        starts = set(starting.signs) if starting is not None else set()
        drops = self.fact(STAR_SIGN_DROPS)
        candy = {str(one["key"]): one for one in drops.candy} if drops is not None else {}
        items = {str(one["key"]): one for one in drops.items} if drops is not None else {}
        for index, sign in self.signs.items():
            row = sign.values
            ui = placement.get(str(index))
            if ui is None:
                self.version.problem(
                    f"StarSigns[{index}] ({row[0]!r}) has no SSignInfoUI row, so "
                    f"where the interface draws it is unknown"
                )
            star_sign = StarSign.from_row(
                row,
                index=index,
                # `_` is the game's blank, and a sign with one bonus pads the
                # other two slots with it.
                bonuses=[value for value in row[1:] if value != "_"],
                keys=list(keys.get(str(index), [])),
                starts_unlocked=row[0] in starts,
                **_drops(keys.get(str(index), []), candy, items),
                x=ui.x if ui else 0,
                y=ui.y if ui else 0,
                interface_row=rows.get(str(index)),
                previous_required=ui.previous_required if ui else 0,
                cost=ui.cost if ui else 0,
            )
            self.add(str(star_sign.name), star_sign)

    def _rows(self) -> dict[str, int]:
        """Each sign's row in the interface, by the index the row names."""
        found: dict[str, int] = {}
        for row, entry in self.interface.items():
            found.setdefault(entry.sign, row)
        return found

    def _placement(self) -> dict[str, StarSignInterface]:
        """Interface rows by the index they name, not by their position."""
        found: dict[str, StarSignInterface] = {}
        for entry in self.interface.values():
            key = entry.sign
            if key in found:
                self.version.problem(
                    f"SSignInfoUI names sign {key} more than once; keeping the first"
                )
                continue
            found[key] = entry
        return found


def _drops(keys: list[str], candy: dict[str, Any], items: dict[str, Any]) -> dict[str, Any]:
    """The candy roll and the item drop the sign's keys feed, each chance its share of the roll."""
    out: dict[str, Any] = {}
    for key in keys:
        if key in candy:
            odds, before = [], 0.0
            for one in candy[key]["odds"]:
                below = 100.0 if one["below"] is None else float(one["below"])
                odds.append((str(one["item"]), round(below - before, 6)))
                before = below
            out.update(candy_hours=float(candy[key]["hours"]), candy=odds)
        if key in items:
            out.update(drop_item=str(items[key]["item"]), drop_one_in=int(items[key]["one_in"]))
    return out
