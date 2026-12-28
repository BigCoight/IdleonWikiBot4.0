"""CompassUpgrade: each compass upgrade with what its screen fills in."""

from __future__ import annotations

from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models._core.term_row import WordsInDescription
from idleonwikibot.models.world_6.compass.compass_upgrade import (
    CompassUpgrade as CompassUpgradeModel,
)
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos.world_6.compass.compass_upgrade_fill_repo import (
    CompassUpgradeFillRepo,
)
from idleonwikibot.repos.world_6.compass.compass_upgrade_repo import CompassUpgradeRepo


class CompassUpgradeRow(CompassUpgradeModel, WordsInDescription):
    """A compass upgrade with what its screen fills in."""

    bonus: LevelCurve | None = None
    dollar: LevelCurve | None = None
    dollar_reads_save: bool | None = None
    shows: str | None = None

    class Meta(CompassUpgradeModel.Meta):
        hide = (*CompassUpgradeModel.Meta.hide, "dollar_reads_save")


class CompassUpgrade(Combined[CompassUpgradeRow]):
    """Each compass upgrade with what its screen fills in."""

    primary = CompassUpgradeRepo
    joins = (Join(CompassUpgradeFillRepo, to="position", drop=("index",)),)
