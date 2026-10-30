"""Every repository at Alchemy and its row model, for a subject's one import. Written by ``library``; a test fails when it is out of date."""

from __future__ import annotations

from idleonwikibot.models.world_2.alchemy.alchemy_bubbles.alchemy_bubble import (
    AlchemyBubble as AlchemyBubble,
)
from idleonwikibot.models.world_2.alchemy.alchemy_bubbles.alchemy_bubble_fill import (
    AlchemyBubbleFill as AlchemyBubbleFill,
)
from idleonwikibot.models.world_2.alchemy.alchemy_bubbles.bubble_cap import (
    BubbleCap as BubbleCap,
)
from idleonwikibot.models.world_2.alchemy.alchemy_liquid_shop_cost import (
    AlchemyLiquidShopCost as AlchemyLiquidShopCost,
)
from idleonwikibot.models.world_2.alchemy.alchemy_rules import (
    AlchemyLevelUpGift as AlchemyLevelUpGift,
)
from idleonwikibot.models.world_2.alchemy.alchemy_rules import (
    AlchemyShopReward as AlchemyShopReward,
)
from idleonwikibot.models.world_2.alchemy.alchemy_vial import AlchemyVial as AlchemyVial
from idleonwikibot.models.world_2.alchemy.alchemy_vial_level import (
    AlchemyVialLevel as AlchemyVialLevel,
)
from idleonwikibot.models.world_2.alchemy.sigils.alchemy_sigil import (
    AlchemySigil as AlchemySigil,
)
from idleonwikibot.repos.world_2.alchemy.alchemy_bubbles.alchemy_bubble_fill_facts import (
    AlchemyBubbleFillFacts as AlchemyBubbleFillFacts,
)
from idleonwikibot.repos.world_2.alchemy.alchemy_bubbles.alchemy_bubble_repo import (
    AlchemyBubbleRepo as AlchemyBubbleRepo,
)
from idleonwikibot.repos.world_2.alchemy.alchemy_bubbles.bubble_cap_facts import (
    BubbleCapFacts as BubbleCapFacts,
)
from idleonwikibot.repos.world_2.alchemy.alchemy_level_up_gift_facts import (
    AlchemyLevelUpGiftFacts as AlchemyLevelUpGiftFacts,
)
from idleonwikibot.repos.world_2.alchemy.alchemy_liquid_shop_cost_repo import (
    AlchemyLiquidShopCostRepo as AlchemyLiquidShopCostRepo,
)
from idleonwikibot.repos.world_2.alchemy.alchemy_rules import AlchemyRules as AlchemyRules
from idleonwikibot.repos.world_2.alchemy.alchemy_rules_facts import (
    AlchemyShopRewardFacts as AlchemyShopRewardFacts,
)
from idleonwikibot.repos.world_2.alchemy.alchemy_rules_facts_row import (
    AlchemyRulesFacts as AlchemyRulesFacts,
)
from idleonwikibot.repos.world_2.alchemy.alchemy_vial_level_repo import (
    AlchemyVialLevelRepo as AlchemyVialLevelRepo,
)
from idleonwikibot.repos.world_2.alchemy.alchemy_vial_repo import (
    AlchemyVialRepo as AlchemyVialRepo,
)
from idleonwikibot.repos.world_2.alchemy.sigils.alchemy_sigil_repo import (
    AlchemySigilRepo as AlchemySigilRepo,
)
