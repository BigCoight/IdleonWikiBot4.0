"""ClamworksUpgrade: each Clamworks upgrade with what its screen fills in (the fills' page 0)."""

from __future__ import annotations

from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models.world_7.the_clamworks.clamworks_upgrade import (
    ClamworksUpgrade as ClamworksUpgradeModel,
)
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos.world_7.the_clamworks.clamworks_fill_repo import (
    ClamworksFillRepo,
)
from idleonwikibot.repos.world_7.the_clamworks.clamworks_upgrade_repo import (
    ClamworksUpgradeRepo,
)


class ClamworksUpgradeRow(ClamworksUpgradeModel):
    """A Clamworks upgrade with what its screen fills in (the fills' page 0)."""

    curve: LevelCurve | None = None
    shows: str | None = None
    formula: str | None = None


class ClamworksUpgrade(Combined[ClamworksUpgradeRow]):
    """Each Clamworks upgrade with what its screen fills in (the fills' page 0)."""

    primary = ClamworksUpgradeRepo
    joins = (Join(ClamworksFillRepo, by="place", to="position", where={"page": 0}, drop=("key", "place", "page")),)
