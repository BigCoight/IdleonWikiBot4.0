"""Minau's measurements."""

from __future__ import annotations

from idleonwikibot.core.text import nth
from idleonwikibot.models.world_5.the_caverns.measurements.hole_measurement import (
    HoleMeasurement,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_5.the_caverns.holes_info import SECTION, entries

#: The paid-in resource, the multiplying stat, the stat names, the bonus text
#: and the base bonus, by position.
COST_RESOURCES, STATS, STAT_NAMES, BONUSES, BASE_BONUSES = section_indexes("HolesInfo", "CanWeAffordMeasurement", "MeasurementBonusTOTAL", "MeasurementStatNames", "MeasurementBonuses", "MeasurementBaseBonus")

#: The suffix that makes a base bonus approach its value instead of growing by
#: it (``MeasurementBaseBonus``).
APPROACHES = "TOT"


class HoleMeasurementRepo(Repository[HoleMeasurement]):
    """`HolesInfo[50]` and `[52..55]`, keyed by the measurement's position.

    The bonus texts fix the rows. A measurement another list does not reach is
    reported and left out; a stat index past the stat names is carried with no
    name.
    """

    sections = (SECTION,)
    place = Place("The Caverns", "Measurements")

    def build(self) -> None:
        found = entries(self, COST_RESOURCES, STATS, STAT_NAMES, BONUSES, BASE_BONUSES)
        if found is None:
            return
        resources, stats, stat_names, bonuses, bases = found
        for index, text in enumerate(bonuses):
            try:
                base = str(bases[index])
                stat = int(stats[index])
                measurement = HoleMeasurement.model_validate(
                    {
                        "index": index,
                        "description": text,
                        "stat_index": stat,
                        "stat": nth(stat_names, stat),
                        "cost_resource": resources[index],
                        "base_bonus": base.removesuffix(APPROACHES),
                        "approaches_cap": base.endswith(APPROACHES),
                    }
                )
            except (ValueError, IndexError) as error:
                self.version.problem(f"HolesInfo[{BONUSES}][{index}]: {error}")
                continue
            self.add(str(index), measurement)
