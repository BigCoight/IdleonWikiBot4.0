"""ClamworksUpgrade: each Clamworks upgrade with what its screen fills in (the fills' page 0)."""

from __future__ import annotations

from idleonwikibot.models.world_7.the_clamworks.clamworks_upgrade import (
    ClamworksUpgrade as ClamworksUpgradeModel,
)
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos.world_7.the_clamworks.clamworks_fill_repo import (
    ClamworksFillRepo,
)
from idleonwikibot.repos.world_7.the_clamworks.clamworks_upgrade_repo import (
    ClamworksUpgradeRepo,
)


class ClamworksUpgrade(Combined[ClamworksUpgradeModel]):
    """Each Clamworks upgrade with what its screen fills in (the fills' page 0)."""

    primary = ClamworksUpgradeRepo
    joins = (Join(ClamworksFillRepo, by="place", to="position", where={"page": 0}, drop=("key", "place", "page")),)
