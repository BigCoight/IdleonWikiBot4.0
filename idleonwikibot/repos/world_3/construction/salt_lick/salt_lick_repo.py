"""SaltLick."""

from __future__ import annotations

from idleonwikibot.models.world_3.construction.salt_lick.salt_lick import SaltLick
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.text.display_name_repo import DisplayNameRepo


class SaltLickRepo(Repository[SaltLick]):
    """`SaltLicks`, one row per upgrade, keyed by its place in the table.

    The game reads an upgrade by that place (`SaltLick(3)` is row 3), and two
    upgrades are fed the same salt (rows 2 and 3 both take `Refinery2`), so the
    salt is not a key: keyed by it, every second upgrade was lost. Each row's
    name is its salt's.
    """

    sections = ("SaltLicks",)
    place = Place("Construction", "Salt Lick")

    def build(self) -> None:
        names = Loader.for_version(self.version).get(DisplayNameRepo)
        for index, raw in enumerate(self.section()):
            try:
                row = SaltLick.from_row(raw)
            except ValueError as error:
                self.version.problem(f"SaltLicks row {index}: {error}")
                continue
            row.display_name = names.resolved(NameSource.ITEM, str(row.item))
            self.add(str(index), row)
