"""The upgrades each Menagerie doubler can be put on."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts, values_by_position
from idleonwikibot.models.world_7.luminous_menagerie.doublable_upgrades import (
    DoublableUpgrades,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section

#: The ``MenagerieStuff`` branch counting each doubler, and the entry of `Research` listing the rows its screen takes it on.
LISTS = dict(zip(
    ("MineheadDoublersOwned", "SushiDoublersOwned", "JellyOpDoublersOwned"),
    section_indexes("Research", "MineheadDoublableUpgrades", "SushiDoublableUpgrades", "JellyDoublableUpgrades"),
    strict=True,
))


class DoublableUpgradesRepo(Repository[DoublableUpgrades]):
    """`Research[59]`, `[60]` and `[61]`, keyed by the branch counting the doubler.

    A click with the doublers on puts one on an upgrade only where its row is in the system's
    list, and the screen shows a shut button on the others. An upgrade outside the list is never doubled.
    """

    sections = ("Research",)
    research_lists = Section(Texts, "Research")
    place = Place("Luminous Menagerie", plumbing=True)

    def build(self) -> None:
        held = values_by_position(self.research_lists)
        for doubler, entry in LISTS.items():
            if entry < len(held):
                self.add(doubler, DoublableUpgrades(doubler=doubler, rows=[int(row) for row in held[entry]]))

    def takes(self, doubler: str, row: int) -> bool:
        """Whether ``doubler`` can be put on the upgrade ``row``: true for a doubler with no list of its own."""
        listed = self.get(doubler)
        return listed is None or row in listed.rows
