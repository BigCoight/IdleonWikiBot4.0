"""The shared build for the three id-to-bonus tables.

The extractor hands the table over as a dict already, so what is left is one
loop. Three repositories with byte-identical bodies apart from the section name is
the difference between fixing a bug here and fixing it three times.
"""

from __future__ import annotations

from idleonwikibot.models._core.bonus_map import BonusMap
from idleonwikibot.models._core.plain_values import TextsByKey
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import value_of


class BonusMapRepo(Repository[BonusMap]):
    """An id-to-bonus table, keyed by the id the game itself gives.

    Subclasses declare only `sections` and `place`. The section is a mapping
    of id to bonus text, so the ids are read from it rather than counted: two of
    the three tables do not start at zero, and numbering by position would shift
    every entry of `IDforCardBonus` and `IDforETCbonus` by one.
    """

    def build(self) -> None:
        try:
            rows = value_of(self.version, TextsByKey, self.sections[0]).values
        except ValueError as error:
            self.version.problem(
                f"{self.sections[0]} is not the id-to-bonus mapping this repository reads: {error}"
            )
            return

        # Sorted numerically rather than by the string key the JSON object
        # carries: "10" sorts before "2" as text, which would publish the ordered
        # view in an order the game never uses.
        for identifier, bonus in sorted(self._numbered(rows)):
            self.add(str(identifier), BonusMap(id=identifier, bonus=bonus))

    def _numbered(self, rows: dict[str, str]) -> list[tuple[int, str]]:
        """The table's entries with their ids read as numbers.

        An id that is not a number is reported and left out: it is not a slot any
        card or item could point at, and guessing a position for it would put a
        bonus under an id the game never uses.
        """
        numbered = []
        for key, bonus in rows.items():
            try:
                numbered.append((int(key), bonus))
            except ValueError:
                self.version.problem(
                    f"{self.sections[0]} has the non-numeric id {key!r}; "
                    f"every id in this table is the number a row points at"
                )
        return numbered
