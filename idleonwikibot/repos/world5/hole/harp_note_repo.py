"""The Hole's harp notes."""

from __future__ import annotations

from idleonwikibot.models.world5.hole.harp import HarpNote
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.overrides import load


class HarpNotesRepo(Repository[HarpNote]):
    """The ten harp notes, keyed by position.

    Names only, from `overrides/hole_tables.toml`. The game ships the harp's
    mechanics and never a note's name, so there is nothing here to read from a
    section -- 3.0 declared `HolesInfo` and then read nothing from it.
    """

    sections = ()
    category = "Worlds/5/Hole"

    def build(self) -> None:
        for index, name in enumerate(load("hole_tables").get("harp_notes", [])):
            self.add(str(index), HarpNote(index=index, name=str(name)))
