"""The worship totems."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.world3.worship import WorshipTotem
from idleonwikibot.repos.base import Repository


class WorshipTotemRepo(Repository[WorshipTotem]):
    """`WorshipBASEinfos` and `WorshipMapType`, keyed by the totem's position.

    Neither table was read by anything before. `WorshipMapType` is a mapping of
    map index to totem number rather than the other way round, so it is turned
    round here; a totem it does not mention keeps map 0 and is reported.

    Keyed by position, not by the monster: the monster is one of nine columns
    and two totems could summon the same one, where the position is what the
    game indexes.
    """

    sections = ("WorshipBASEinfos", "WorshipMapType")
    columns_from = "WorshipBASEinfos"
    category = "Worlds/3"

    def build(self) -> None:
        maps = self._maps(self.section("WorshipMapType"))
        for index, row in enumerate(self.section("WorshipBASEinfos")):
            if index not in maps:
                self.version.problem(
                    f"WorshipMapType names no map for totem {index}"
                )
            try:
                totem = WorshipTotem.from_row(
                    row, index=index, map_index=maps.get(index, 0)
                )
            except ValueError as error:
                self.version.problem(f"WorshipBASEinfos row {index}: {error}")
                continue
            self.add(str(index), totem)

    def _maps(self, entries: Any) -> dict[int, int]:
        """Totem number to the map it is on, from a table written the other way.

        The section is a mapping of *map* to *totem* -- `{"26": 0, "63": 1}` --
        so it is turned round here. Where two maps name the same totem the first
        is kept; a totem is on one map and the second would be a change worth
        seeing rather than a value to overwrite silently.
        """
        found: dict[int, int] = {}
        if not isinstance(entries, dict):
            self.version.problem(
                f"WorshipMapType is a {type(entries).__name__}, not the "
                f"map-to-totem mapping this repository reads"
            )
            return found
        for where, totem in entries.items():
            try:
                found.setdefault(int(str(totem)), int(str(where)))
            except ValueError:
                self.version.problem(
                    f"WorshipMapType says map {where!r} holds totem {totem!r}, "
                    f"which is not a pair of numbers"
                )
        return found
