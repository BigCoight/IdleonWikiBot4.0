"""RiftBonus: each Rift bonus with the level it opens at and its description."""

from __future__ import annotations

from idleonwikibot.models._core.types import Count
from idleonwikibot.models.world_4.rift.rift_bonus import RiftBonus as RiftBonusModel
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos.world_4.rift.rift_bonus_repo import RiftBonusRepo
from idleonwikibot.repos.world_4.rift.rift_level_repo import RiftBonusDetailRepo


class RiftBonusRow(RiftBonusModel):
    """A RiftBonus row joined with RiftBonusDetailRepo."""

    opens_at: Count | None = None
    description: str | None = None


class RiftBonus(Combined[RiftBonusRow]):
    """Each Rift bonus with the level it opens at and its description."""

    row = RiftBonusRow

    primary = RiftBonusRepo
    joins = (Join(RiftBonusDetailRepo, drop=("index", "name")),)
