"""Measurements: each of Minau's measurements with its stat's name and its price by level (``MeasurementCost``)."""

from __future__ import annotations

from idleonwikibot.facts.world_5.the_caverns.measurements.measurement_cost_rule import (
    MEASUREMENT_COST,
)
from idleonwikibot.models._core.rule_price import RulePrice
from idleonwikibot.models._core.types import DisplayText
from idleonwikibot.models.world_5.the_caverns.hole_measurement import HoleMeasurement
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.rule_declaration import Mode, Rule
from idleonwikibot.repos.world_5.the_caverns.measurements.hole_measurement_repo import (
    HoleMeasurementRepo,
    MeasurementStatRepo,
)


class MeasurementRow(HoleMeasurement):
    """A measurement with its stat's name and its price by level (``MeasurementCost``)."""

    stat: DisplayText | None = None
    cost: RulePrice | None = None


class Measurement(Combined[MeasurementRow]):
    """`HoleMeasurementRepo`'s measurements with their stat's name and ``MeasurementCost`` as ``cost``."""

    primary = HoleMeasurementRepo
    joins = (
        Join(MeasurementStatRepo, on="stat_index", to="position", rename={"name": "stat"}, drop=("index",)),
        Join(Rule(MEASUREMENT_COST, "MeasurementCost", over=HoleMeasurementRepo, args=("index",), mode=Mode.PRICED), into="cost"),
    )
