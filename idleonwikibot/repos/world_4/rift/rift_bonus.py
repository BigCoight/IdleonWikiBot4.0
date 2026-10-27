"""RiftBonus: each Rift bonus with the level it opens at and its description."""

from __future__ import annotations

from idleonwikibot.models.world_4.rift.rift_bonus import RiftBonus as RiftBonusModel
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos.world_4.rift.rift_bonus_repo import RiftBonusRepo
from idleonwikibot.repos.world_4.rift.rift_level_repo import RiftBonusDetailRepo


class RiftBonus(Combined[RiftBonusModel]):
    """Each Rift bonus with the level it opens at and its description."""

    primary = RiftBonusRepo
    joins = (Join(RiftBonusDetailRepo, drop=("index", "name")),)
