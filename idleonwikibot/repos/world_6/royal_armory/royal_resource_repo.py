"""The Royal Guardian's resource table."""

from __future__ import annotations

from idleonwikibot.models.world_6.royal_armory.royal_resource import RoyalResource
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class RoyalResourceRepo(Repository[RoyalResource]):
    """`RoyalResources`, keyed by position.

    Eighty rows of four numbers and not one word anywhere in the table, so
    every column is named from the code that draws and fills the node.
    """

    sections = ("RoyalResources",)
    place = Place("Royal Armory")

    def build(self) -> None:
        for index, row in enumerate(self.section()):
            try:
                self.add(str(index), RoyalResource.from_row(row, index=index))
            except ValueError as error:
                self.version.problem(f"RoyalResources row {index}: {error}")
