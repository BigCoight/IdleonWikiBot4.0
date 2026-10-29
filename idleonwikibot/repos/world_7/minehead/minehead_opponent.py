"""MineheadOpponent: each Minehead opponent with its fight."""

from __future__ import annotations

from idleonwikibot.models._core.types import Count, Numeric
from idleonwikibot.models.world_7.minehead.minehead_opponent import (
    MineheadOpponent as MineheadOpponentModel,
)
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos.world_7.minehead.minehead_opponent_fight_repo import (
    MineheadOpponentFightRepo,
)
from idleonwikibot.repos.world_7.minehead.minehead_opponent_repo import (
    MineheadOpponentRepo,
)


class MineheadOpponentRow(MineheadOpponentModel):
    """A MineheadOpponent row joined with MineheadOpponentFightRepo."""

    hit_points: Numeric | None = None
    depth_charges: Count | None = None


class MineheadOpponent(Combined[MineheadOpponentRow]):
    """Each Minehead opponent with its fight."""

    row = MineheadOpponentRow

    primary = MineheadOpponentRepo
    joins = (Join(MineheadOpponentFightRepo, drop=("position",)),)
