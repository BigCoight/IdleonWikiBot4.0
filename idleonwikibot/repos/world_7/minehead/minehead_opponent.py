"""MineheadOpponent: each Minehead opponent with its fight."""

from __future__ import annotations

from idleonwikibot.models._core.bonus_face import GivesItsAmount
from idleonwikibot.models._core.term_row import KeyedByPosition, WordsInBonus
from idleonwikibot.models._core.types import Count, Numeric
from idleonwikibot.models.world_7.minehead.minehead_opponent import (
    MineheadOpponent as MineheadOpponentModel,
)
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos.world_7.minehead.minehead_opponent_fight_repo import (
    MineheadOpponentFightRepo,
)
from idleonwikibot.repos.world_7.minehead.minehead_opponent_repo import (
    MineheadOpponentRepo,
)


class MineheadOpponentRow(GivesItsAmount, MineheadOpponentModel, KeyedByPosition, WordsInBonus):
    """A Minehead opponent with its fight."""

    hit_points: Numeric | None = None
    depth_charges: Count | None = None


class MineheadOpponent(Combined[MineheadOpponentRow]):
    """Each Minehead opponent with its fight."""

    primary = MineheadOpponentRepo
    joins = (Join(MineheadOpponentFightRepo, drop=("position",)),)
