"""ArcadeBonus: each Arcade Shop bonus with its cost to max, one row per bonus."""

from __future__ import annotations

from idleonwikibot.models._core.types import Numeric
from idleonwikibot.models.world_2.arcade.arcade_bonus import (
    ArcadeBonus as ArcadeBonusModel,
)
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos.world_2.arcade.arcade_bonus_price_repo import (
    ArcadeCostToMaxReducedRepo,
    ArcadeCostToMaxRepo,
)
from idleonwikibot.repos.world_2.arcade.arcade_bonus_repo import ArcadeBonusRepo


class ArcadeBonusRow(ArcadeBonusModel):
    """An arcade bonus with the gold balls it takes to max."""

    cost_to_max: Numeric | None = None
    cost_to_max_reduced: Numeric | None = None


class ArcadeBonus(Combined[ArcadeBonusRow]):
    """`ArcadeBonusRepo`'s bonuses, keyed ``Bonus N``, with their gold balls to max
    (``ArcadeCost`` summed, without the Gold Ball Stamp and with it).

    The shop's level steps price and multiply every bonus alike, so they stay
    `ArcadeLevelStepRepo`, one row per level.
    """

    primary = ArcadeBonusRepo
    joins = (
        Join(ArcadeCostToMaxRepo, key="Bonus {}", rename={"total": "cost_to_max"}),
        Join(ArcadeCostToMaxReducedRepo, key="Bonus {}", rename={"total": "cost_to_max_reduced"}),
    )
