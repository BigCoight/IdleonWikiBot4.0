"""SuperTalent: each talent with whether it can be made super, and the tab it is laid out on."""

from __future__ import annotations

from idleonwikibot.models._core.rule_price import RULE_NAMED
from idleonwikibot.models.talents.super_talent import SuperTalentAnswers
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos.talents.super_talent_ban_repo import SuperTalentBanRepo
from idleonwikibot.repos.talents.super_talent_lock_repo import SuperTalentLockRepo
from idleonwikibot.repos.talents.talent_repo import TalentRepo
from idleonwikibot.repos.talents.talent_tab_repo import TalentTabRepo


class SuperTalentRow(SuperTalentAnswers):
    """A talent joined with the super talent tests' answers and its tab."""


class SuperTalent(Combined[SuperTalentRow]):
    """Each talent with the super talent tests' answers."""

    primary = TalentRepo
    joins = (
        Join(SuperTalentBanRepo, drop=RULE_NAMED, rename={"holds": "banned"}),
        Join(SuperTalentLockRepo, drop=RULE_NAMED, rename={"holds": "needs_unlock"}),
        Join(TalentTabRepo),
    )
