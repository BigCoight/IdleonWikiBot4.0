"""``Module:SuperTalents/data.json``: the talents a super cannot be put on, and those waiting for an unlock.

- **Banned** (`SuperTalent`): every real talent the game's ban test refuses, by its number.
- **Needs unlock** (`SuperTalent`): every real talent the talent screen refuses until its unlock is bought.

A real talent is one the game gives a description (`TalentDetail.real`); the numbers it leaves blank are left out.
Each row carries the tab that lays the talent out (`TalentTabRepo`), and `TalentCard` its picture and the link to its card on the page explaining it.
- **Unlock** (`SuperTalentUnlockRepo`): that unlock, the Royal Armory upgrade and the bonus it must reach.
"""

from __future__ import annotations

from idleonwikibot.core.wiki.subject import Subject, Table, Values
from idleonwikibot.core.wiki.talent_cards import TalentCard
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.talents.super_talent import SuperTalent
from idleonwikibot.repos.talents.super_talent_unlock_repo import SuperTalentUnlockRepo


class SuperTalents(Subject):
    """``Module:SuperTalents/data.json``'s two talent tables and the unlock, data only: ``Module:SuperTalents`` lays them out."""

    place = Place("Talents")
    table_notes = False

    banned = Table(SuperTalent, key="id", row=TalentCard, where=("banned", "detail.real"), fields=("name", "tab"))
    needs_unlock = Table(SuperTalent, key="id", row=TalentCard, where=("needs_unlock", "detail.real"), fields=("name", "tab"))
    unlock = Values(SuperTalentUnlockRepo)
