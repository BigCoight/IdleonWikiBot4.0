"""The shared build for the three id-to-bonus tables.

3.0 had three repositories whose `generateRepo` bodies were byte-identical apart
from the section name, each running the same regular expression over the section
text. 4.0's extractor hands the table over as a dict already, so what is left is
one loop -- and one loop written once is the difference between fixing a bug here
and fixing it three times.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.misc.bonus_map import BonusMap
from idleonwikibot.repos.base import Repository


class BonusMapRepo(Repository[BonusMap]):
    """An id-to-bonus table, keyed by the id the game itself gives.

    Subclasses declare only `sections` and `category`. The section is a mapping
    of id to bonus text, so the ids are read from it rather than counted: two of
    the three tables do not start at zero, and numbering by position would shift
    every entry of `IDforCardBonus` and `IDforETCbonus` by one.
    """

    category = "Misc/BonusMap"

    def build(self) -> None:
        rows: Any = self.section()
        if not isinstance(rows, dict):
            self.version.problem(
                f"{self.sections[0]} is a {type(rows).__name__}, not the "
                f"id-to-bonus mapping this repository reads"
            )
            return

        # Sorted numerically rather than by the string key the JSON object
        # carries: "10" sorts before "2" as text, which would publish the ordered
        # view in an order the game never uses.
        for identifier, bonus in sorted(self._numbered(rows)):
            self.add(str(identifier), BonusMap(id=identifier, bonus=str(bonus)))

    def _numbered(self, rows: dict[str, Any]) -> list[tuple[int, Any]]:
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
