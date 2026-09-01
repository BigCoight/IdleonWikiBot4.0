"""What each map's portals cost."""

from __future__ import annotations

from idleonwikibot.models.misc.map_info import MapInfo
from idleonwikibot.repos.base import Repository

#: Lists in a `MapDetails` row: the portal requirements, then a list whose first
#: value is the crowd limit, then screen coordinates nothing reads.
PORTALS, CROWD = 0, 1


class MapPortalsRepo(Repository[MapInfo]):
    """Portal requirements and crowd limits, keyed by map index.

    The key is the index as a string, because these are joined to the other map
    tables by position and the section carries no name of its own.

    **Built for other repositories and written to no file.** `MapRepo` publishes
    both of these fields under the map's own name, which is what the index meant
    all along.
    """

    sections = ("MapDetails",)
    category = "Misc"
    exported = False

    def build(self) -> None:
        for index, row in enumerate(self.section()):
            if len(row) <= CROWD or not row[CROWD]:
                self.version.problem(
                    f"MapDetails[{index}] holds {len(row)} list(s); expected the "
                    f"portal requirements at [{PORTALS}] and a crowd limit at "
                    f"[{CROWD}][0]"
                )
                continue
            try:
                info = MapInfo(
                    id=index,
                    portal_requirements=row[PORTALS],
                    max_on_screen=row[CROWD][0],
                )
            except ValueError as error:
                self.version.problem(f"MapDetails[{index}]: {error}")
                continue
            self.add(str(index), info)
