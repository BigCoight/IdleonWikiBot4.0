"""Whether each talent can be made super only once its unlock is bought, by the talent screen's test."""

from __future__ import annotations

from idleonwikibot.facts.talents.super_talents import SUPER_TALENTS
from idleonwikibot.repos._core.bound_rules import HoldsRepo
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_declaration import Mode, Rule
from idleonwikibot.repos.talents.talent_repo import TalentRepo


class SuperTalentLockRepo(HoldsRepo):
    """One row per talent, keyed as the talent: whether making it super waits for an unlock a fresh
    account lacks."""

    place = Place("Talents")
    declared = Rule(SUPER_TALENTS, "guardian", over=TalentRepo, terms=(("this._SkillIconSelected", "id"),), mode=Mode.HOLDS)
