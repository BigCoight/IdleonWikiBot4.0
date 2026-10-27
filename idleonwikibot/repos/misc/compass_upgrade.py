"""CompassUpgrade: each compass upgrade with what its screen fills in."""

from __future__ import annotations

from idleonwikibot.models.misc.compass_upgrade import (
    CompassUpgrade as CompassUpgradeModel,
)
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos.misc.compass_upgrade_fill_repo import CompassUpgradeFillRepo
from idleonwikibot.repos.misc.compass_upgrade_repo import CompassUpgradeRepo


class CompassUpgrade(Combined[CompassUpgradeModel]):
    """Each compass upgrade with what its screen fills in."""

    primary = CompassUpgradeRepo
    joins = (Join(CompassUpgradeFillRepo, to="position", drop=("index",)),)
