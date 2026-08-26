"""Prayers."""

from __future__ import annotations

from idleonwikibot.models.world3.prayer import Prayer
from idleonwikibot.repos.base import Repository

#: Which Wave Arena a prayer unlocks in. The row gives an index, not a name, and
#: the names are not in the section -- 3.0 carried the same list. Kept here
#: rather than in an override because it is positional, not editorial: adding a
#: zone means the game added one, and the index would already have moved.
ZONES = (
    "Goblin Gorefest",
    "Wakawaka War",
    "Acorn Assault",
    "Frosty Firefight",
    "Clash of Cans",
    "FILLER",
)

#: Column layout of one row.
NAME, BONUS, CURSE, X1, X2, ID, COST_MULT, WAVE, ZONE, MAX_LEVEL = range(10)


class PrayerRepo(Repository[Prayer]):
    sections = ("PrayerInfo",)
    category = "Worlds/3"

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
                prayer = Prayer.model_validate(
                    {
                        "name": row[NAME],
                        "bonus": row[BONUS],
                        "curse": row[CURSE],
                        "x1": row[X1],
                        "x2": row[X2],
                        "id": row[ID],
                        "cost_mult": row[COST_MULT],
                        "unlock_wave": row[WAVE],
                        # The soul is the zone's, one-indexed as an item name.
                        "soul": f"Soul{zone + 1}",
                        "unlock_zone": ZONES[zone],
                        # Max level arrived in 1.50; older rows are nine wide.
                        "max_level": row[MAX_LEVEL] if len(row) > MAX_LEVEL else -1,
                    }
                )
            except (ValueError, IndexError) as error:
                self.version.problem(f"PrayerInfo row {index}: {error}")
                continue
            self.add(prayer.name, prayer)
