"""Summoning opponents."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import (
    Texts,
    maybe_number_of,
    number_of,
    values_by_position,
    whole_of,
)
from idleonwikibot.models.world_6.summoning.summoning_battle import SummoningBattle
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place

#: The `SummonEnemies` sub-lists holding one value per opponent.
ENEMY_ID, PICTURE_X_OFFSET, PICTURE_Y_OFFSET, _UNIT_LIST_VALUE, NAME, WIN_BONUS = (
    section_indexes(
        "SummonEnemies",
        "SummoningStoneEnemyId",
        "SummoningBattlePictureXOffset",
        "SummoningBattlePictureYOffset",
        "SummoningBattleUnitListValue",
        "SummoningBattleName",
        "SummoningBattleWinBonus",
    )
)
WIN_BONUS_VALUE, DIFFICULTY = section_indexes(
    "SummonEnemies", "SummoningBattleWinBonusValue", "SummoningBattleDifficulty"
)

#: The name the game gives a position that holds no opponent.
NO_OPPONENT = "_"


class SummoningBattleRepo(Repository[SummoningBattle]):
    """`SummonEnemies[0..5]`, `[7]` and `[8]`, keyed by the opponent's name.

    The per-opponent lists share one index, and the name list fixes how many
    positions there are. **`SummonEnemies[0]` is longer than the rest**: the
    ids past the end of the name list have no opponent and are not rows.

    **A position named `_` is not an opponent.** Its bonus and difficulty are
    `_` as well; it is left out, and each row carries its position as ``index`` so
    the gaps cost no row its place. `SummonEnemies[6]` and `[9..14]` are lists
    of other lengths and are not read here.
    """

    enemy_lists = Section(Texts, "SummonEnemies")
    place = Place("Summoning")

    def build(self) -> None:
        lists = values_by_position(self.enemy_lists)
        if len(lists) <= DIFFICULTY:
            self.version.problem(
                f"SummonEnemies has {len(lists)} sub-lists; the opponents need "
                f"{DIFFICULTY + 1}. The layout may have changed."
            )
            return
        for index, name in enumerate(lists[NAME]):
            if name == NO_OPPONENT:
                continue
            try:
                battle = SummoningBattle(
                    index=index,
                    enemy_id=lists[ENEMY_ID][index],
                    picture_x_offset=number_of(lists[PICTURE_X_OFFSET][index]),
                    picture_y_offset=number_of(lists[PICTURE_Y_OFFSET][index]),
                    name=name,
                    win_bonus=whole_of(lists[WIN_BONUS][index]),
                    win_bonus_value=number_of(lists[WIN_BONUS_VALUE][index]),
                    difficulty=maybe_number_of(lists[DIFFICULTY][index]),
                )
            except (ValueError, IndexError) as error:
                self.version.problem(f"SummonEnemies opponent {index}: {error}")
                continue
            self.add(str(battle.name), battle)
