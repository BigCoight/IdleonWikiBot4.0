"""Summoning's stones: their opponents and bosses."""

from __future__ import annotations

import re

from idleonwikibot.facts.world_6.summoning.summoning_essence_glyphs import (
    SUMMONING_ESSENCE_GLYPHS,
)
from idleonwikibot.facts.world_6.summoning.summoning_stones import SUMMONING_STONES
from idleonwikibot.models._core.plain_values import (
    Texts,
    number_of,
    number_or_none,
    values_by_position,
    values_of,
)
from idleonwikibot.models.world_6.summoning.summoning_stone import SummoningStone
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section
from idleonwikibot.repos.world_6.summoning.summoning_battle_repo import NAME, NO_OPPONENT

#: `SummonEnemies`: the opponent ids, and each boss's base damage and HP.
ENEMY_ID, BOSS_DAMAGE, BOSS_HP = section_indexes(
    "SummonEnemies",
    "SummoningStoneEnemyId",
    "SummoningStoneBossDamage",
    "SummoningStoneBossHp",
)

#: The stone walking on from its first opponent (the White stone), and the boss mode.
FIRST_STONE, BOSS_MODE = "0", "11"


class SummoningStoneRepo(Repository[SummoningStone]):
    """One row per boss in ``SummonEnemies[14]``, keyed by the stone.

    Stone 0's opponents are its first one and the ids after it that share its
    stem; stone ``k``'s are ``DeathNoteMobs[k - offset]`` found in
    ``SummonEnemies[0]``. A stone the fact gives its own count of fights fields
    that many and no more (stone 7 fields 18 of its list's 24); every other
    stone fields its whole list. A position named ``_`` holds no opponent (as
    `SummoningBattleRepo` reads it); a fight whose Deathnote monster has no
    opponent is reported and left out. Without the code fact the stones have no
    opponents and no boss position, and keep their boss figures. A stone's
    essence icon is the character of ``summoning_essence_glyphs``' text at the
    stone's number; a stone past the essences the screen draws has none.
    """

    enemy_lists = Section(Texts, "SummonEnemies")
    deathnote_rows = Section(Texts, "DeathNoteMobs")
    place = Place("Summoning", plumbing=True)
    facts_optional = True

    #: The `SummonEnemies` positions that hold an opponent.
    _fields: set[int]

    def build(self) -> None:
        enemies = values_by_position(self.enemy_lists)
        deathnote = values_of(self.deathnote_rows)
        if len(enemies) <= BOSS_HP:
            self.version.problem(
                f"SummonEnemies has {len(enemies)} sub-lists; the bosses need {BOSS_HP + 1}"
            )
            return
        ids = list(enemies[ENEMY_ID])
        names = list(enemies[NAME])
        self._fields = {at for at, name in enumerate(names) if name != NO_OPPONENT}
        found = self.fact(SUMMONING_STONES)
        first = dict(found.first_opponent or {}) if found is not None else {}
        offset = found.deathnote_offset if found is not None else None
        fights = dict(found.fights or {}) if found is not None else {}
        boss_first = ids.index(first[BOSS_MODE]) if first.get(BOSS_MODE) in ids else None
        icons = self.fact(SUMMONING_ESSENCE_GLYPHS)
        for stone in range(len(enemies[BOSS_HP])):
            try:
                row = SummoningStone(
                    stone=stone,
                    opponents=self._opponents(
                        stone, ids, first, offset, deathnote, fights
                    ),
                    boss=boss_first + stone if boss_first is not None else None,
                    boss_damage=number_of(enemies[BOSS_DAMAGE][stone])
                    if stone < len(enemies[BOSS_DAMAGE])
                    else None,
                    boss_hp=number_or_none(enemies[BOSS_HP][stone]),
                    essence_font=icons.font if icons is not None else None,
                    essence_glyph=icons.glyphs[stone] if icons is not None and stone < len(icons.glyphs) else None,
                )
            except ValueError as error:
                self.version.problem(f"Summoning stone {stone}: {error}")
                continue
            self.add(str(stone), row)

    def _opponents(
        self,
        stone: int,
        ids: list[str],
        first: dict[str, str],
        offset: object,
        deathnote: list[list[str]],
        fights: dict[str, int],
    ) -> list[int]:
        most = fights.get(str(stone))
        if stone == int(FIRST_STONE):
            start = first.get(FIRST_STONE)
            if start not in ids:
                return []
            stem = re.sub(r"\d+$", "", start)
            at = ids.index(start)
            out: list[int] = []
            while (
                at < len(ids)
                and re.sub(r"\d+$", "", ids[at]) == stem
                and (most is None or len(out) < most)
            ):
                if at in self._fields:
                    out.append(at)
                at += 1
            return out
        if not isinstance(offset, int) or not 0 <= stone - offset < len(deathnote):
            return []
        out = []
        for fight, monster in enumerate(deathnote[stone - offset][:most]):
            if monster in ids and ids.index(monster) in self._fields:
                out.append(ids.index(monster))
            else:
                self.version.problem(
                    f"Summoning stone {stone}: fight {fight + 1} is {monster}, which is in "
                    f"DeathNoteMobs and fields no opponent"
                )
        return out
