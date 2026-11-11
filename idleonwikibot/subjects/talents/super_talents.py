"""``Module:SuperTalents/data.json``: the talents a super cannot be put on, and those waiting for an unlock.

- **Banned** (`SuperTalent`): every talent the game's ban test refuses, by its number.
- **Needs unlock** (`SuperTalent`): every talent the talent screen refuses until its unlock is bought.
- **Unlock** (`SuperTalentUnlockRepo`): that unlock, the Royal Armory upgrade and the bonus it must reach.
"""

from __future__ import annotations

from idleonwikibot.core.wiki.subject import Subject, Table, Values
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.talents.super_talent import SuperTalent
from idleonwikibot.repos.talents.super_talent_unlock_repo import SuperTalentUnlockRepo


class SuperTalents(Subject):
    """``Module:SuperTalents/data.json``'s two talent tables and the unlock, data only: ``Module:SuperTalents`` lays them out."""

    place = Place("Talents")
    table_notes = False

    banned = Table(SuperTalent, key="id", where="banned", fields=("name",))
    needs_unlock = Table(SuperTalent, key="id", where="needs_unlock", fields=("name",))
    unlock = Values(SuperTalentUnlockRepo)
