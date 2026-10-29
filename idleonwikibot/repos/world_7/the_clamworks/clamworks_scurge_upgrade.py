"""ClamworksScurgeUpgrade: each Scurge upgrade with what its screen fills in (the fills' page 1)."""

from __future__ import annotations

from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models.world_7.the_clamworks.clamworks_scurge_upgrade import (
    ClamworksScurgeUpgrade as ClamworksScurgeUpgradeModel,
)
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos.world_7.the_clamworks.clamworks_fill_repo import (
    ClamworksFillRepo,
)
from idleonwikibot.repos.world_7.the_clamworks.clamworks_scurge_upgrade_repo import (
    ClamworksScurgeUpgradeRepo,
)


class ClamworksScurgeUpgradeRow(ClamworksScurgeUpgradeModel):
    """A ClamworksScurgeUpgrade row joined with ClamworksFillRepo."""

    curve: LevelCurve | None = None
    shows: str | None = None
    formula: str | None = None


class ClamworksScurgeUpgrade(Combined[ClamworksScurgeUpgradeRow]):
    """Each Scurge upgrade with what its screen fills in (the fills' page 1)."""

    row = ClamworksScurgeUpgradeRow

    primary = ClamworksScurgeUpgradeRepo
    joins = (Join(ClamworksFillRepo, by="place", to="position", where={"page": 1}, drop=("key", "place", "page")),)
