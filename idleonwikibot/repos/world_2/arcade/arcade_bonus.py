"""ArcadeBonus: each Arcade Shop bonus with its cost to max, one row per bonus."""

from __future__ import annotations

from idleonwikibot.models._core.types import Numeric
from idleonwikibot.models.world_2.arcade.arcade_bonus import (
    ArcadeBonus as ArcadeBonusModel,
)
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos.world_2.arcade.arcade_bonus_cost_repo import ArcadeBonusCostRepo
from idleonwikibot.repos.world_2.arcade.arcade_bonus_repo import ArcadeBonusRepo


class ArcadeBonusRow(ArcadeBonusModel):
    """A ArcadeBonus row joined with ArcadeBonusCostRepo."""

    cost_to_max: Numeric | None = None
    cost_to_max_reduced: Numeric | None = None


class ArcadeBonus(Combined[ArcadeBonusRow]):
    """`ArcadeBonusRepo`'s bonuses, keyed ``Bonus N``, with `ArcadeBonusCostRepo`'s gold balls to max.

    The shop's level steps price and multiply every bonus alike, so they stay
    `ArcadeLevelStepRepo`, one row per level.
    """

    row = ArcadeBonusRow

    primary = ArcadeBonusRepo
    joins = (Join(ArcadeBonusCostRepo, key="Bonus {}", drop=("index",)),)
