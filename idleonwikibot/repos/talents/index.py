"""Every repository at Talents and its row model, for a subject's one import. Written by ``library``; a test fails when it is out of date."""

from __future__ import annotations

from idleonwikibot.models.talents.active_talent import ActiveTalent as ActiveTalent
from idleonwikibot.models.talents.talent import Talent as Talent
from idleonwikibot.models.talents.talent_bonus_rule import (
    TalentBonusRule as TalentBonusRule,
)
from idleonwikibot.models.talents.talent_bonus_rule import (
    TalentTotalBonus as TalentTotalBonus,
)
from idleonwikibot.models.talents.talent_cap_booster import (
    TalentCapBooster as TalentCapBooster,
)
from idleonwikibot.models.talents.talent_cap_bubble import (
    TalentCapBubble as TalentCapBubble,
)
from idleonwikibot.models.talents.talent_detail import TalentDetail as TalentDetail
from idleonwikibot.models.talents.talent_enhancement import (
    TalentEnhancement as TalentEnhancement,
)
from idleonwikibot.models.talents.talent_enhancement_threshold import (
    TalentEnhancementThreshold as TalentEnhancementThreshold,
)
from idleonwikibot.models.talents.talent_tree import TalentTree as TalentTree
from idleonwikibot.repos.talents.active_talent_repo import (
    ActiveTalentRepo as ActiveTalentRepo,
)
from idleonwikibot.repos.talents.talent_bonus_rule_facts import (
    TalentBonusRuleFacts as TalentBonusRuleFacts,
)
from idleonwikibot.repos.talents.talent_cap_booster_facts import (
    TalentCapBoosterFacts as TalentCapBoosterFacts,
)
from idleonwikibot.repos.talents.talent_cap_bubble_facts import (
    TalentCapBubbleFacts as TalentCapBubbleFacts,
)
from idleonwikibot.repos.talents.talent_detail_repo import (
    TalentDetailRepo as TalentDetailRepo,
)
from idleonwikibot.repos.talents.talent_enhancement_repo import (
    TalentEnhancementRepo as TalentEnhancementRepo,
)
from idleonwikibot.repos.talents.talent_enhancement_threshold_facts import (
    TalentEnhancementThresholdFacts as TalentEnhancementThresholdFacts,
)
from idleonwikibot.repos.talents.talent_pick_facts import (
    TalentPickFacts as TalentPickFacts,
)
from idleonwikibot.repos.talents.talent_repo import TalentRepo as TalentRepo
from idleonwikibot.repos.talents.talent_total_bonus_facts import (
    TalentTotalBonusFacts as TalentTotalBonusFacts,
)
from idleonwikibot.repos.talents.talent_tree_repo import TalentTreeRepo as TalentTreeRepo
