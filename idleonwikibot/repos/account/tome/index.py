"""Every repository at Tome and its row model, for a subject's one import. Written by ``library``; a test fails when it is out of date."""

from __future__ import annotations

from idleonwikibot.models.account.tome.tome_bonus import TomeBonus as TomeBonus
from idleonwikibot.models.account.tome.tome_line import TomeLine as TomeLine
from idleonwikibot.models.account.tome.tome_rules import TomeBonusRule as TomeBonusRule
from idleonwikibot.models.account.tome.tome_rules import TomeBubble as TomeBubble
from idleonwikibot.models.account.tome.tome_rules import (
    TomeEpilogueRow as TomeEpilogueRow,
)
from idleonwikibot.models.account.tome.tome_rules import TomeRules as TomeRules
from idleonwikibot.repos.account.tome.tome_bonus_listing_repo import (
    TomeBonusListingRepo as TomeBonusListingRepo,
)
from idleonwikibot.repos.account.tome.tome_bonus_listing_repo import (
    TomeBonusRuleRepo as TomeBonusRuleRepo,
)
from idleonwikibot.repos.account.tome.tome_bonus_listing_repo import (
    TomeBubbleRepo as TomeBubbleRepo,
)
from idleonwikibot.repos.account.tome.tome_bonus_listing_repo import (
    TomeEpilogueRepo as TomeEpilogueRepo,
)
from idleonwikibot.repos.account.tome.tome_bonus_repo import (
    TomeBonusRepo as TomeBonusRepo,
)
from idleonwikibot.repos.account.tome.tome_line_repo import TomeLineRepo as TomeLineRepo
from idleonwikibot.repos.account.tome.tome_listing_repo import (
    TomeListingRepo as TomeListingRepo,
)
from idleonwikibot.repos.account.tome.tome_listing_repo import (
    TomeOpeningRepo as TomeOpeningRepo,
)
from idleonwikibot.repos.account.tome.tome_rules_facts import (
    TomeRulesFacts as TomeRulesFacts,
)
