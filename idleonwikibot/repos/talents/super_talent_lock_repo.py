"""Whether each talent can be made super only once its unlock is bought, by the talent screen's test."""

from __future__ import annotations

from idleonwikibot.facts.talents.super_talents import SUPER_TALENTS
from idleonwikibot.repos._core.declared import Tested, TestedRepo
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.talents.talent_repo import TalentRepo


class SuperTalentLockRepo(TestedRepo):
    """One row per talent, keyed as the talent: whether making it super waits for an unlock a fresh
    account lacks."""

    place = Place("Talents")
    tested = Tested(SUPER_TALENTS, "guardian", over=TalentRepo, terms=(("this._SkillIconSelected", "id"),))
