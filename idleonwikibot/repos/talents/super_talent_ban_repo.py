"""Whether each talent can be made super, by the game's ban test run on its number."""

from __future__ import annotations

from idleonwikibot.facts.talents.super_talents import SUPER_TALENTS
from idleonwikibot.repos._core.bound_rules import HoldsRepo
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_declaration import Mode, Rule
from idleonwikibot.repos.talents.talent_repo import TalentRepo


class SuperTalentBanRepo(HoldsRepo):
    """One row per talent, keyed as the talent: whether no super can be put on it."""

    place = Place("Talents")
    declared = Rule(SUPER_TALENTS, "banned", over=TalentRepo, terms=(("t", "id"),), mode=Mode.HOLDS)
