"""Prayers."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models._core.types import spaced
from idleonwikibot.models.world_3.worship.prayers.worship_prayer import WorshipPrayer
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import RandoListRepo

#: The `RANDOlist` entry naming the Wave Arenas a prayer unlocks in: the row gives
#: an index into it (`overrides/tables/randolist.toml` names the entry).
ZONES = "td_areas"

#: The two columns the row does not hand straight to the model. Every other
#: column is declared on `WorshipPrayer` itself, so this is the whole of what is left.
ZONE = section_column(8)
MAX_LEVEL = section_column(9)


class WorshipPrayerRepo(Repository[WorshipPrayer]):
    prayers = Section(Texts, "PrayerInfo")
    place = Place("Worship", "Prayers")

    areas: RandoListRepo

    def build(self) -> None:
        zones = [spaced(one) for one in self.areas.elements(ZONES)]
        for index, entry in self.prayers.items():
            row = entry.values
            try:
                zone = int(row[ZONE])
            except (ValueError, IndexError) as error:
                self.version.problem(f"PrayerInfo row {index}: {error}")
                continue
            if not 0 <= zone < len(zones):
                self.version.problem(
                    f"PrayerInfo row {index}: unlock zone {zone} is outside the "
                    f"{len(zones)} zones RANDOlist's {ZONES} names."
                )
                continue
            try:
                prayer = WorshipPrayer.from_row(
                    row,
                    # The soul is the zone's, one-indexed as an item name.
                    soul=f"Soul{zone + 1}",
                    unlock_zone=zones[zone],
                    # Max level arrived in 1.50; older rows are nine wide.
                    max_level=row[MAX_LEVEL] if len(row) > MAX_LEVEL else -1,
                )
            except (ValueError, IndexError) as error:
                self.version.problem(f"PrayerInfo row {index}: {error}")
                continue
            self.add(prayer.name, prayer)
