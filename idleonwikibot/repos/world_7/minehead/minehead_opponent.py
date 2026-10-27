"""MineheadOpponent: each Minehead opponent with its fight."""

from __future__ import annotations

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


class MineheadOpponent(Combined[MineheadOpponentModel]):
    """Each Minehead opponent with its fight."""

    primary = MineheadOpponentRepo
    joins = (Join(MineheadOpponentFightRepo, drop=("position",)),)
