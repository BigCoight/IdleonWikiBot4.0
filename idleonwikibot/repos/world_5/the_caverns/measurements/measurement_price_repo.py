"""What each measurement's next level costs (``MeasurementCost``)."""

from __future__ import annotations

from idleonwikibot.facts.world_5.the_caverns.measurements.measurement_cost_rule import (
    MEASUREMENT_COST,
)
from idleonwikibot.repos._core.declared import Priced, PricedRepo
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_5.the_caverns.measurements.hole_measurement_repo import (
    HoleMeasurementRepo,
)


class MeasurementPriceRepo(PricedRepo):
    """Each measurement's price by level, keyed as `HoleMeasurementRepo`."""

    place = Place("The Caverns", "Measurements")
    priced = Priced(MEASUREMENT_COST, "MeasurementCost", over=HoleMeasurementRepo, args=("index",))
