"""Every repository at Bonus Index and its row model, for a subject's one import. Written by ``library``; a test fails when it is out of date."""

from __future__ import annotations

from idleonwikibot.models.plumbing.bonus_index.bonus_cap import BonusCap as BonusCap
from idleonwikibot.models.plumbing.bonus_index.bonus_entry import BonusEntry as BonusEntry
from idleonwikibot.models.plumbing.bonus_index.bonus_term import BonusTerm as BonusTerm
from idleonwikibot.models.plumbing.bonus_index.named_bonus import NamedBonus as NamedBonus
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import StatBonus as StatBonus
from idleonwikibot.models.plumbing.bonus_index.stat_list import StatList as StatList
from idleonwikibot.repos.plumbing.bonus_index.bonus_cap_repo import (
    BonusCapRepo as BonusCapRepo,
)
from idleonwikibot.repos.plumbing.bonus_index.bonus_entry_repo import (
    BonusEntryRepo as BonusEntryRepo,
)
from idleonwikibot.repos.plumbing.bonus_index.bonus_term_repo import (
    BonusTermRepo as BonusTermRepo,
)
from idleonwikibot.repos.plumbing.bonus_index.named_bonus_repo import (
    NamedBonusRepo as NamedBonusRepo,
)
from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import (
    StatBonusRepo as StatBonusRepo,
)
from idleonwikibot.repos.plumbing.bonus_index.stat_list_repo import (
    StatListRepo as StatListRepo,
)
