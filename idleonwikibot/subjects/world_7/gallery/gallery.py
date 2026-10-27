"""``Module:Gallery/data.json``: The Gallery's slot grades and nametag deposits.

- **Slot grades** (`GallerySlotGradeFacts`): each grade's trophy multiplier and
  the podium level that gives it, where one does.
- **Nametags** (`NametagDepositFacts`): the multiplier by nametags deposited.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_7.gallery.gallery_slot_grade_facts import (
    GallerySlotGradeFacts,
)
from idleonwikibot.repos.world_7.gallery.nametag_deposit_facts import NametagDepositFacts


class Gallery(Subject):
    """The slot grades' multipliers and the nametag deposits'."""

    place = Place("Gallery")

    # A multiplier is drawn as a percentage of the trophy's bonus. A slot type's
    # name is the wiki's: a note's type= on the notes page.
    grades = Table("grade_rows", key="grade", fields=("multiplier",))
    nametags = Table("nametag_rows", key="deposited", fields=("multiplier",))

    def grade_rows(self) -> list[Any]:
        return list(self.source.repo(GallerySlotGradeFacts).as_list)

    def nametag_rows(self) -> list[Any]:
        return list(self.source.repo(NametagDepositFacts).as_list)
