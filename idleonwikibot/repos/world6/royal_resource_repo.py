"""The Royal Guardian's resource table."""

from __future__ import annotations

from idleonwikibot.models.world6.royal_resource import RoyalResource
from idleonwikibot.repos.base import Repository


class RoyalResourceRepo(Repository[RoyalResource]):
    """`RoyalResources`, keyed by position.

    Eighty rows of four numbers and not one word anywhere in the table, so
    nothing here can be named from the data. Catalogued rather than left out --
    a table nobody has read is worse than one read and admittedly not understood
    -- and every column asked about.
    """

    sections = ("RoyalResources",)
    category = "Worlds/6"

    def build(self) -> None:
        for index, row in enumerate(self.section()):
            try:
                self.add(str(index), RoyalResource.from_row(row, index=index))
            except ValueError as error:
                self.version.problem(f"RoyalResources row {index}: {error}")
