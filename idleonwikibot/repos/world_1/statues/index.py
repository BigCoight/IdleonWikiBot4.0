"""Every repository at Statues and its row model, for a subject's one import. Written by ``library``; a test fails when it is out of date."""

from __future__ import annotations

from idleonwikibot.models.world_1.statues.statue import StatueData as StatueData
from idleonwikibot.models.world_1.statues.statue_flair import StatueFlair as StatueFlair
from idleonwikibot.repos.world_1.statues.statue import Statue as Statue
from idleonwikibot.repos.world_1.statues.statue_flair_repo import (
    StatueFlairRepo as StatueFlairRepo,
)
from idleonwikibot.repos.world_1.statues.statue_repo import StatueRepo as StatueRepo
