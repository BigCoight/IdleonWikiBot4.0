"""CompassRules: the Compass's constants: coin monsters and the Wind Walker's rules."""

from __future__ import annotations

from idleonwikibot.models._core.types import Numeric
from idleonwikibot.models.world_6.compass.compass_rules import (
    CompassRules as CompassRulesModel,
)
from idleonwikibot.models.world_6.compass.windwalker_rules import WeaknessStep
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_6.compass.compass_rules_repo import CompassRulesRepo
from idleonwikibot.repos.world_6.compass.windwalker_rules_facts import (
    WindwalkerRulesFacts,
)

#: The one row's key: the primary's.
KEY = "compass"


class CompassRulesRow(CompassRulesModel):
    """The Compass's constants in one row: coin monsters and the Wind Walker's rules."""

    hp_base: Numeric | None = None
    hp_constant: Numeric | None = None
    hp_power_scale: Numeric | None = None
    hp_power: Numeric | None = None
    hp_square_scale: Numeric | None = None
    hp_growth: Numeric | None = None
    weakness_below: list[WeaknessStep] | None = None
    weakness_column: int | None = None
    elements: list[str] | None = None
    surplus_column: int | None = None
    surplus_word: str | None = None
    surplus_times: Numeric | None = None
    surplus_add: Numeric | None = None
    surplus_growth: Numeric | None = None
    dust_floor: Numeric | None = None
    cost_divisor: Numeric | None = None
    group_base: Numeric | None = None
    group_list: int | None = None
    group_scale: Numeric | None = None


class CompassRules(Combined[CompassRulesRow]):
    """The Compass's constants: coin monsters and the Wind Walker's rules. One row, under the primary's key."""

    primary = CompassRulesRepo
    place = Place("Compass", plumbing=True)
    joins = (
        Join(WindwalkerRulesFacts, key=KEY),
    )
