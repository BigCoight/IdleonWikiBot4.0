"""The Royal Guardian's resource table."""

from __future__ import annotations

from idleonwikibot.models.world_6.royal_armory.royal_resource import RoyalResource
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place


class RoyalResourceRepo(Repository[RoyalResource]):
    """`RoyalResources`, keyed by position.

    Eighty rows of four numbers and not one word anywhere in the table, so
    every column is named from the code that draws and fills the node.
    """

    resources = Section(RoyalResource, "RoyalResources", position="index")
    place = Place("Royal Armory")

    def build(self) -> None:
        self.add_rows(self.resources)

