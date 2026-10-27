"""The worship totems."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.world_3.worship.worship import WorshipTotem
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import load
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.achievements.achievement_repo import AchievementRepo
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import RandoListRepo

#: The `RANDOlist` entry naming the totems, by its name in `overrides/tables/randolist.toml`.
TOTEM_NAMES = "td_areas"
#: How that list writes a totem it does not name.
PLACEHOLDER = "Tower_Defence_"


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
    place = Place("Worship")

    lists: RandoListRepo
    achievements: AchievementRepo

    def build(self) -> None:
        maps = self._maps(self.section("WorshipMapType"))
        names = self._names()
        for index, row in enumerate(self.section("WorshipBASEinfos")):
            if index not in maps:
                self.version.problem(
                    f"WorshipMapType names no map for totem {index}"
                )
            try:
                totem = WorshipTotem.from_row(
                    row, index=index, map_index=maps.get(index, 0), name=names.get(index, "")
                )
            except ValueError as error:
                self.version.problem(f"WorshipBASEinfos row {index}: {error}")
                continue
            self.add(str(index), totem)

    def _names(self) -> dict[int, str]:
        """Each totem's name: the game's totem list, and for a placeholder in it the name its
        achievement gives (`overrides/names/worship_totem_names.toml`), kept only while that
        achievement's description still holds it."""
        found = {at: name for at, name in enumerate(self.lists.elements(TOTEM_NAMES))
                 if not name.startswith(PLACEHOLDER)}
        for entry in load("worship_totem_names").get("totem", []):
            index, name = int(entry["index"]), str(entry["name"])
            # The achievements are keyed and described with the game's underscores as spaces.
            achievement = self.achievements.get(str(entry["achievement"]).replace("_", " "))
            if achievement is None or name.replace("_", " ") not in str(achievement.description):
                self.version.problem(f"WorshipTotemRepo: achievement {entry['achievement']!r} no longer names "
                                     f"totem {index} {name!r}")
                continue
            found.setdefault(index, name)
        return {at: name.replace("_", " ") for at, name in found.items()}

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
