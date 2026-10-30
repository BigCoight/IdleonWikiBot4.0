"""Every repository at Bonus Index and its row model, for a subject's one import. Written by ``library``; a test fails when it is out of date."""

from __future__ import annotations

from idleonwikibot.models.plumbing.bonus_index.named_bonus import NamedBonus as NamedBonus
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import StatBonus as StatBonus
from idleonwikibot.repos.plumbing.bonus_index.named_bonus_repo import (
    NamedBonusRepo as NamedBonusRepo,
)
from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import (
    StatBonusRepo as StatBonusRepo,
)
