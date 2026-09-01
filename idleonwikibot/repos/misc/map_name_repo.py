"""Map names."""

from __future__ import annotations

from idleonwikibot.models.misc.map_name import MapName
from idleonwikibot.repos.base import Repository

#: The internal name the game pads unused map slots with. It is not in
#: `overrides/layout/placeholders.toml`: a single letter is too easy a match to put in
#: a list applied to every repository in the tree, so it is recognised here.
PADDING = "Z"


class MapNameRepo(Repository[MapName]):
    """Every map slot, keyed by internal name.

    Two sections joined by position, so a length mismatch is reported and the
    shorter one wins -- reading past the end of either would pair a name with
    the wrong map, which is worse than stopping short and saying so.

    **Built for other repositories and written to no file.** `MapRepo` publishes
    every field of this one beside the rest of what a map is, and a name table
    on its own only made a reader join by an index nothing explained.
    """

    sections = ("MapName", "MapDispName")
    category = "Misc"
    ts_keyed = True
    exported = False

    def is_placeholder(self, key: str, value: MapName) -> bool:
        """161 of the 327 slots are padding, all named ``Z``.

        Keyed, they would collide with each other and with the one real map that
        would arbitrarily win. Kept in the ordered export, because the position
        is the index every other map table joins on.
        """
        return key == PADDING or super().is_placeholder(key, value)

    def build(self) -> None:
        internal = self.section("MapName")
        display = self.section("MapDispName")
        if len(internal) != len(display):
            self.version.problem(
                f"MapName holds {len(internal)} entries against MapDispName's "
                f"{len(display)}; reading the shorter of the two"
            )
        for index, (name, shown) in enumerate(zip(internal, display, strict=False)):
            self.add(name, MapName(id=index, internal_name=name, name=shown))
