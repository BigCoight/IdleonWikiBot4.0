"""ClamworksScurgeUpgrade: each Scurge upgrade with what its screen fills in (the fills' page 1)."""

from __future__ import annotations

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


class ClamworksScurgeUpgrade(Combined[ClamworksScurgeUpgradeModel]):
    """Each Scurge upgrade with what its screen fills in (the fills' page 1)."""

    primary = ClamworksScurgeUpgradeRepo
    joins = (Join(ClamworksFillRepo, by="place", to="position", where={"page": 1}, drop=("key", "place", "page")),)
