"""CoralReefUpgrade."""

from __future__ import annotations

from idleonwikibot.models.world_7.coral_reef.coral_reef_upgrade import CoralReefUpgrade
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section


class CoralReefUpgradeRepo(Repository[CoralReefUpgrade]):
    rows = Section(CoralReefUpgrade, "CoralReef")
    place = Place("Coral Reef")
