"""Every repository at Pets and its row model, for a subject's one import. Written by ``library``; a test fails when it is out of date."""

from __future__ import annotations

from idleonwikibot.models.account.pets.companion import Companion as Companion
from idleonwikibot.models.account.pets.companion_bundle import (
    CompanionBundle as CompanionBundle,
)
from idleonwikibot.models.account.pets.companion_food import (
    CompanionFood as CompanionFood,
)
from idleonwikibot.models.account.pets.companion_legacy_odds import (
    CompanionLegacyOdds as CompanionLegacyOdds,
)
from idleonwikibot.models.account.pets.companion_odds import (
    CompanionOdds as CompanionOdds,
)
from idleonwikibot.models.account.pets.companion_pool import (
    CompanionPool as CompanionPool,
)
from idleonwikibot.repos.account.pets.companion_bundle_repo import (
    CompanionBundleRepo as CompanionBundleRepo,
)
from idleonwikibot.repos.account.pets.companion_food_facts import (
    CompanionFoodFacts as CompanionFoodFacts,
)
from idleonwikibot.repos.account.pets.companion_legacy_odds_facts import (
    CompanionLegacyOddsFacts as CompanionLegacyOddsFacts,
)
from idleonwikibot.repos.account.pets.companion_odds_facts import (
    CompanionOddsFacts as CompanionOddsFacts,
)
from idleonwikibot.repos.account.pets.companion_pool_repo import (
    CompanionPoolRepo as CompanionPoolRepo,
)
from idleonwikibot.repos.account.pets.companion_repo import CompanionRepo as CompanionRepo
