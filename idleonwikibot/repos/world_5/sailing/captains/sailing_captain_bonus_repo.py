"""CaptainBonus."""

from __future__ import annotations

from idleonwikibot.models.world_5.sailing.captains.sailing_captain_bonus import (
    SailingCaptainBonus,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section


class SailingCaptainBonusRepo(Repository[SailingCaptainBonus]):
    rows = Section(SailingCaptainBonus, "CaptainBonuses")
    place = Place("Sailing", "Captains")
