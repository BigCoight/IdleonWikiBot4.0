"""Fishing weights and lines."""

from __future__ import annotations

from idleonwikibot.models.world_2.fishing.fishing_toolkit import FishingToolkit
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.places import Place

#: What each group of `FishToolkitInfo` is, in order. The section is two bare
#: lists and says nothing about either, but the items that grant them are named
#: `Weight1`..`Weight14` and `Line1`..`Line14`, so the group names are the
#: game's own -- and they have to match, because the item looks its tackle up by
#: its internal name.
TOOLKIT_GROUPS = ("Weight", "Line")


class FishingToolkitRepo(Repository[FishingToolkit]):
    """Tackle, keyed the way the items that grant it are named.

    Row 0 of each group is the tackle a character starts with; no item grants it,
    so `Weight0` and `Line0` are keys nothing looks up. They are real rows and
    are kept.

    A third group would be a tackle kind nobody has named. It is reported rather
    than numbered: the two known groups are still right, and inventing a prefix
    for the third would produce keys no item could ever match.
    """

    sections = ("FishToolkitInfo",)
    place = Place("Fishing")
    ts_keyed = True
    names_from = NameSource.ITEM

    def build(self) -> None:
        groups = self.section()
        if len(groups) != len(TOOLKIT_GROUPS):
            self.version.problem(
                f"FishToolkitInfo holds {len(groups)} group(s); "
                f"repos/world_2/fishing/fishing_toolkit_repo.py names "
                f"{len(TOOLKIT_GROUPS)}: {', '.join(TOOLKIT_GROUPS)}"
            )
        for index, rows in enumerate(groups):
            if index >= len(TOOLKIT_GROUPS):
                continue
            kind = TOOLKIT_GROUPS[index]
            for position, raw in enumerate(rows):
                try:
                    toolkit = FishingToolkit.from_row(raw)
                except ValueError as error:
                    self.version.problem(f"FishToolkitInfo {kind}{position}: {error}")
                    continue
                self.add(f"{kind}{position}", toolkit)
