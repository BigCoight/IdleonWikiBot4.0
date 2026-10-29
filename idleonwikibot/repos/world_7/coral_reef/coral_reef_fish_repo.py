"""The Coral Reef's caged fish."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts, values_by_position
from idleonwikibot.models.world_7.coral_reef.coral_reef_fish import CoralReefFish
from idleonwikibot.overrides.constants.world_7.coral_reef import NO_MAP
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place

#: Which entry of `Spelunky` holds the fish, and how one is delimited.
SPELUNKY_ROW = section_index("Spelunky", "CoralReefFishSpelunkyRow")
DELIMITER = ","

#: The map the game gives a fish it has not placed.


class CoralReefFishRepo(Repository[CoralReefFish]):
    """`Spelunky[19]`, keyed by the fish's position.

    A fish on map 999 is a placeholder. It stays in the ordered view, whose
    positions line up with the `CoralReef` rows the fish unlock, and out of the
    keyed one.
    """

    sections = ("Spelunky",)
    spelunky_lists = Section(Texts, "Spelunky")
    place = Place("Coral Reef", plumbing=True)
    row_path = (SPELUNKY_ROW, DELIMITER)

    def build(self) -> None:
        section = values_by_position(self.spelunky_lists)
        if len(section) <= SPELUNKY_ROW:
            self.version.problem(
                f"Spelunky has {len(section)} entries; the Coral Reef fish were "
                f"at {SPELUNKY_ROW}. The list's layout may have changed."
            )
            return
        for index, entry in enumerate(section[SPELUNKY_ROW]):
            try:
                fish = CoralReefFish.from_row(str(entry).split(DELIMITER), index=index)
            except ValueError as error:
                self.version.problem(f"Spelunky[{SPELUNKY_ROW}][{index}]: {error}")
                continue
            self.add(str(index), fish)

    def is_placeholder(self, key: str, value: CoralReefFish) -> bool:
        """Recognised from the map: the key is a position."""
        return value.map_id == NO_MAP
