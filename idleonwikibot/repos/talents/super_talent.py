"""SuperTalent: each talent with whether it can be made super."""

from __future__ import annotations

from idleonwikibot.models.talents.talent import Talent
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos.talents.super_talent_ban_repo import SuperTalentBanRepo
from idleonwikibot.repos.talents.super_talent_lock_repo import SuperTalentLockRepo
from idleonwikibot.repos.talents.talent_repo import TalentRepo

#: What a rule test's row holds beside its answer: the rule's name and the row's key.
NAMED = ("fact", "rule", "row")


class SuperTalentRow(Talent):
    """A talent; ``banned``: no super can be put on it; ``needs_unlock``: it can be made super only
    once its unlock is bought."""

    banned: bool | None = None
    needs_unlock: bool | None = None


class SuperTalent(Combined[SuperTalentRow]):
    """Each talent with the super talent tests' answers."""

    primary = TalentRepo
    joins = (
        Join(SuperTalentBanRepo, drop=NAMED, rename={"holds": "banned"}),
        Join(SuperTalentLockRepo, drop=NAMED, rename={"holds": "needs_unlock"}),
    )
