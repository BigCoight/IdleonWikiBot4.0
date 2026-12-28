"""Every repository at Poppy and its row model, for a subject's one import. Written by ``library``; a test fails when it is out of date."""

from __future__ import annotations

from idleonwikibot.models._core.owl_upgrade import PoppyUpgrade as PoppyUpgrade
from idleonwikibot.models.world_2.poppy.poppy_bonus import PoppyBonus as PoppyBonus
from idleonwikibot.repos.world_2.poppy.poppy_bonus_repo import (
    PoppyBonusRepo as PoppyBonusRepo,
)
from idleonwikibot.repos.world_2.poppy.poppy_upgrade_repo import (
    PoppyUpgradeRepo as PoppyUpgradeRepo,
)
