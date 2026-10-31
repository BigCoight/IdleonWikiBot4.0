"""The Hole's harp notes."""

from __future__ import annotations

import re

from idleonwikibot.models.overrides.tables.hole_tables import HoleTablesFile
from idleonwikibot.models.plumbing.assets.asset_records import AssetRecord
from idleonwikibot.models.world_5.the_caverns.the_harp.harp import HarpNote
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos._core.places import Place

#: A note's picture, which the harp draws by the note's number.
NOTE_PICTURE = re.compile(r"assets/data/HoleHarpNote(\d+)\.png")


class HarpNoteRepo(Repository[HarpNote]):
    """The ten harp notes, keyed by position.

    Names from `overrides/tables/hole_tables.toml`: the game ships the harp's
    mechanics and a picture per note, never a note's name. The pictures are the
    check: a build shipping more or fewer notes than the names is reported.
    """

    files = Section(AssetRecord, "_assets", optional=True)
    place = Place("The Caverns", "The Harp")

    def build(self) -> None:
        names = override_file(HoleTablesFile).harp_notes
        for index, name in enumerate(names):
            self.add(str(index), HarpNote(index=index, name=name))
        pictures = {int(found.group(1)) for one in self.files.values() if (found := NOTE_PICTURE.fullmatch(one.id))}
        if pictures and pictures != set(range(len(names))):
            self.version.problem(
                f"hole_tables.toml names {len(names)} harp notes; the build draws {len(pictures)} "
                f"(HoleHarpNote{min(pictures)} to {max(pictures)})"
            )
