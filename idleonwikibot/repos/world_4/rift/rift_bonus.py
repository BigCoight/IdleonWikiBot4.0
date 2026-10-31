"""RiftBonus: each Rift bonus with the level it opens at and its description."""

from __future__ import annotations

from idleonwikibot.models._core.types import Count
from idleonwikibot.models.world_4.rift.rift_bonus import RiftBonus as RiftBonusModel
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos.world_4.rift.rift_bonus_repo import RiftBonusRepo
from idleonwikibot.repos.world_4.rift.rift_level_repo import RiftBonusDetailRepo


class RiftBonusRow(RiftBonusModel):
    """A Rift bonus with the level it opens at and its description."""

    opens_at: Count | None = None
    description: str | None = None


class RiftBonus(Combined[RiftBonusRow]):
    """Each Rift bonus with the level it opens at and its description."""

    primary = RiftBonusRepo
    joins = (Join(RiftBonusDetailRepo, drop=("index", "name")),)
