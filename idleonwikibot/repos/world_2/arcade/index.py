"""Every repository at Arcade and its row model, for a subject's one import. Written by ``library``; a test fails when it is out of date."""

from __future__ import annotations

from idleonwikibot.models._core.earlier_value import EarlierValue as EarlierValue
from idleonwikibot.models._core.rule_price import RuleTested as RuleTested
from idleonwikibot.models.world_2.arcade.arcade_bucket_draw import (
    ArcadeDraw as ArcadeDraw,
)
from idleonwikibot.models.world_2.arcade.arcade_companion import (
    ArcadeCompanion as ArcadeCompanion,
)
from idleonwikibot.models.world_2.arcade.arcade_grant import ArcadeGrant as ArcadeGrant
from idleonwikibot.models.world_2.arcade.arcade_level_step import (
    ArcadeLevelCounter as ArcadeLevelCounter,
)
from idleonwikibot.models.world_2.arcade.arcade_odds import ArcadeOdds as ArcadeOdds
from idleonwikibot.models.world_2.arcade.arcade_odds_total import (
    ArcadeOddsTotal as ArcadeOddsTotal,
)
from idleonwikibot.models.world_2.arcade.arcade_reward import ArcadeReward as ArcadeReward
from idleonwikibot.models.world_2.arcade.arcade_shop_bonus import (
    ArcadeShopBonus as ArcadeShopBonus,
)
from idleonwikibot.models.world_2.arcade.arcade_shop_bonus import (
    ArcadeShopStep as ArcadeShopStep,
)
from idleonwikibot.models.world_2.arcade.omega_ball_drop import (
    OmegaBallDrop as OmegaBallDrop,
)
from idleonwikibot.repos.world_2.arcade.arcade_bonus import ArcadeBonus as ArcadeBonus
from idleonwikibot.repos.world_2.arcade.arcade_bonus_repo import (
    ArcadeBonusRepo as ArcadeBonusRepo,
)
from idleonwikibot.repos.world_2.arcade.arcade_buckets import (
    ArcadeBucketRepo as ArcadeBucketRepo,
)
from idleonwikibot.repos.world_2.arcade.arcade_buckets import (
    ArcadeBucketRewardRepo as ArcadeBucketRewardRepo,
)
from idleonwikibot.repos.world_2.arcade.arcade_buckets import (
    ArcadeDrawRepo as ArcadeDrawRepo,
)
from idleonwikibot.repos.world_2.arcade.arcade_companions import (
    ArcadeCompanionInputRepo as ArcadeCompanionInputRepo,
)
from idleonwikibot.repos.world_2.arcade.arcade_companions import (
    ArcadeCompanionRepo as ArcadeCompanionRepo,
)
from idleonwikibot.repos.world_2.arcade.arcade_grant_facts import (
    ArcadeGrantFacts as ArcadeGrantFacts,
)
from idleonwikibot.repos.world_2.arcade.arcade_levels import (
    ArcadeLevelBonusRepo as ArcadeLevelBonusRepo,
)
from idleonwikibot.repos.world_2.arcade.arcade_levels import (
    ArcadeLevelCounterRepo as ArcadeLevelCounterRepo,
)
from idleonwikibot.repos.world_2.arcade.arcade_levels import (
    ArcadeLevelStepRepo as ArcadeLevelStepRepo,
)
from idleonwikibot.repos.world_2.arcade.arcade_odds_repo import (
    ArcadeOddsRepo as ArcadeOddsRepo,
)
from idleonwikibot.repos.world_2.arcade.arcade_odds_repo import (
    ArcadeOddsTotalRepo as ArcadeOddsTotalRepo,
)
from idleonwikibot.repos.world_2.arcade.arcade_reward_repo import (
    ArcadeRewardRepo as ArcadeRewardRepo,
)
from idleonwikibot.repos.world_2.arcade.arcade_shop import (
    ArcadeEffectHistory as ArcadeEffectHistory,
)
from idleonwikibot.repos.world_2.arcade.arcade_shop import ArcadeShop as ArcadeShop
from idleonwikibot.repos.world_2.arcade.arcade_shop import (
    ArcadeShopBonusRepo as ArcadeShopBonusRepo,
)
from idleonwikibot.repos.world_2.arcade.arcade_shop import (
    ArcadeShopStepLevelRepo as ArcadeShopStepLevelRepo,
)
from idleonwikibot.repos.world_2.arcade.arcade_shop import (
    ArcadeShopStepRepo as ArcadeShopStepRepo,
)
from idleonwikibot.repos.world_2.arcade.arcade_shop import (
    ArcadeShopStepsRepo as ArcadeShopStepsRepo,
)
from idleonwikibot.repos.world_2.arcade.omega_ball_drop_facts import (
    OmegaBallDropFacts as OmegaBallDropFacts,
)
