"""The bonuses the Bell can roll."""

from __future__ import annotations

from idleonwikibot.models.world_5.the_caverns.the_bell.bell import BellBonus
from idleonwikibot.repos._core.across import Chunks
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class BellBonusRepo(Repository[BellBonus]):
    """``HolesInfo``'s ``BellBonuss``, a description then its per-level value, keyed by the bonus's position."""

    bonuses = Chunks(BellBonus, "HolesInfo", "BellBonuss", position="index")
    place = Place("The Caverns", "The Bell")
