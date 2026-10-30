"""One entry of the game's positional list-of-lists."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class RandoList(Model):
    """A single list from ``RANDOlist``.

    The section is a bare array of arrays. The game indexes into it by position
    and nothing in the bundle says what any entry means, so ``name`` comes from
    ``overrides/tables/randolist.toml`` and is empty for entries nobody has identified.
    """

    index: int
    name: str = ""
    elements: list[str]

    class Meta:
        match_on = "name"
        hide = ("index",)

    @property
    def is_named(self) -> bool:
        return bool(self.name)

    def render(self) -> str:
        label = self.name or f"#{self.index}"
        return f"{label} ({len(self.elements)})"


class RandoListName(OverrideRow):
    """A name given to one entry of a list-of-lists section, as ``overrides/tables/<section>.toml`` keeps it."""

    index: int
    name: str
    #: The entry's first elements when it was named: the check that it has not moved.
    sample: list[str] = []
    #: The entry is replaced whole each patch, so there is nothing stable to check.
    volatile: bool = False
    #: The system whose screen reads the entry, where the code shows one.
    system: str = ""
    #: The entry is interface layout, accounted for and joined onto no repository's rows.
    interface: bool = False
    #: The entry is engine plumbing (a save migration, test data), accounted for and joined onto nothing.
    engine: bool = False


class RandoListNames(OverrideFile):
    """A list-of-lists section's names file (``overrides/tables/<section>.toml``): one row per named entry."""

    entry: list[RandoListName] = []

