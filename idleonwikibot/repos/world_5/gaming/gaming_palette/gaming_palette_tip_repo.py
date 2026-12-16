"""The gaming palette screen's messages."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_5.gaming.gaming_palette.gaming_palette_tip import (
    GamingPaletteTip,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section

#: The entry of the ragged `Spelunky` array holding the messages.
MESSAGES = section_index("Spelunky", "GamingPaletteTipMessages")


class GamingPaletteTipRepo(Repository[GamingPaletteTip]):
    """`Spelunky[15]`, keyed by position."""

    sections = ("Spelunky",)
    messages = Section(Texts, "Spelunky", entry=MESSAGES, one=True, optional=True)
    place = Place("Gaming", "Gaming Palette", plumbing=True)

    def build(self) -> None:
        held = self.messages
        if held is None:
            self.version.problem(
                f"Spelunky has no entry {MESSAGES}; the palette messages were at "
                f"{MESSAGES}. The array's layout may have changed."
            )
            return
        for index, text in enumerate(held.values):
            self.add(str(index), GamingPaletteTip(index=index, text=text))
