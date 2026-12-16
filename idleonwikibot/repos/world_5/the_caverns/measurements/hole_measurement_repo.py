"""Minau's measurements, and the stats that multiply them."""

from __future__ import annotations

from idleonwikibot.models.world_5.the_caverns.hole_measurement import (
    HoleMeasurement,
    MeasurementStat,
)
from idleonwikibot.repos._core.across import Across
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class HoleMeasurementRepo(Repository[HoleMeasurement]):
    """``HolesInfo``'s measurement entries side by side, keyed by the measurement's position: the bonus texts fix
    the rows."""

    measurements = Across(HoleMeasurement, "HolesInfo", position="index", description="MeasurementBonuses",
                          stat_index="MeasurementBonusTOTAL", cost_resource="CanWeAffordMeasurement",
                          base_bonus="MeasurementBaseBonus", approaches_cap="MeasurementBaseBonus")
    place = Place("The Caverns", "Measurements")


class MeasurementStatRepo(Repository[MeasurementStat]):
    """``HolesInfo``'s ``MeasurementStatNames``, keyed by the stat's position."""

    stats = Across(MeasurementStat, "HolesInfo", position="index", name="MeasurementStatNames")
    place = Place("The Caverns", "Measurements")
