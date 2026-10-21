"""Prayers."""

from __future__ import annotations

from idleonwikibot.models.world3.worship_prayer import WorshipPrayer
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.places import Place

#: Which Wave Arena a prayer unlocks in. The row gives an index, not a name, and
#: the names are not in the section. Kept here rather than in an override
#: because it is positional, not editorial: adding a
#: zone means the game added one, and the index would already have moved.
ZONES = (
    "Goblin Gorefest",
    "Wakawaka War",
    "Acorn Assault",
    "Frosty Firefight",
    "Clash of Cans",
    "FILLER",
)

#: The two columns the row does not hand straight to the model. Every other
#: column is declared on `WorshipPrayer` itself, so this is the whole of what is left.
ZONE, MAX_LEVEL = 8, 9


class WorshipPrayerRepo(Repository[WorshipPrayer]):
    sections = ("PrayerInfo",)
    place = Place("Worship", "Prayers")

    def build(self) -> None:
        for index, row in enumerate(self.section()):
            try:
                zone = int(row[ZONE])
            except (ValueError, IndexError) as error:
                self.version.problem(f"PrayerInfo row {index}: {error}")
                continue
            if not 0 <= zone < len(ZONES):
                self.version.problem(
                    f"PrayerInfo row {index}: unlock zone {zone} is outside the "
                    f"{len(ZONES)} zones known here."
                )
                continue
            try:
                prayer = WorshipPrayer.from_row(
                    row,
                    # The soul is the zone's, one-indexed as an item name.
                    soul=f"Soul{zone + 1}",
                    unlock_zone=ZONES[zone],
                    # Max level arrived in 1.50; older rows are nine wide.
                    max_level=row[MAX_LEVEL] if len(row) > MAX_LEVEL else -1,
                )
            except (ValueError, IndexError) as error:
                self.version.problem(f"PrayerInfo row {index}: {error}")
                continue
            self.add(prayer.name, prayer)
