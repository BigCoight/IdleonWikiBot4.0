"""What a Jade Emporium upgrade unlocks elsewhere, from the game's code."""

from __future__ import annotations

from typing import Any

from idleonwikibot.facts.world_6.sneaking.jade_emporium.emporium_unlocks import (
    EMPORIUM_UNLOCKS,
)
from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_6.sneaking.jade_emporium.emporium_unlock import (
    EmporiumUnlock,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place

#: The section a lab bonus row is read from; its first column is the bonus's index in the lab.
NINJA_INFO = "NinjaInfo"


class EmporiumUnlockFacts(Repository[EmporiumUnlock]):
    """The ``emporium_unlocks`` code fact, a row per upgrade keyed by its index.

    A build extracted before the fact existed holds nothing here.
    """

    ninja = Section(Texts, NINJA_INFO)
    place = Place("Sneaking", "Jade Emporium")
    facts_optional = True

    def build(self) -> None:
        found = self.fact(EMPORIUM_UNLOCKS)
        if found is None:
            return
        rows = self.ninja
        by: dict[int, dict[str, Any]] = {}
        for one in found.lab:
            by.setdefault(one["upgrade"], {})["lab_bonus"] = int(rows[one["row"]].values[0])
        for cell in found.sets:
            by.setdefault(int(str(cell["upgrade"])), {}).update(
                set_list=str(cell["list"]), set_at=[int(at) for at in cell["at"]],
                set_value=int(str(cell["value"])))
        for run in found.ranges:
            by.setdefault(run["upgrade"], {}).update(range_from=run["from"], range_to=run["to"])
        for upgrade in sorted(by):
            self.add(str(upgrade), EmporiumUnlock(upgrade=upgrade, **by[upgrade]))
