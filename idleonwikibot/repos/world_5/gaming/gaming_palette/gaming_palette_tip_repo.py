"""The gaming palette screen's messages."""

from __future__ import annotations

from idleonwikibot.models.world_5.gaming.gaming_palette.gaming_palette_tip import (
    GamingPaletteTip,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place

#: The entry of the ragged `Spelunky` array holding the messages.
MESSAGES = section_index("Spelunky", "GamingPaletteTipMessages")


class GamingPaletteTipRepo(Repository[GamingPaletteTip]):
    """`Spelunky[15]`, keyed by position."""

    sections = ("Spelunky",)
    place = Place("Gaming", "Gaming Palette", plumbing=True)

    def build(self) -> None:
        section = self.section()
        if len(section) <= MESSAGES:
            self.version.problem(
                f"Spelunky has {len(section)} entries; the palette messages were at "
                f"{MESSAGES}. The array's layout may have changed."
            )
            return
        for index, text in enumerate(section[MESSAGES]):
            self.add(str(index), GamingPaletteTip(index=index, text=str(text)))
