"""``Module:Gallery/data.json``: The Gallery's slot grades and nametag deposits.

- **Slot grades** (`GallerySlotGradeRepo`): each grade's trophy multiplier and
  the podium level that gives it, where one does.
- **Nametags** (`NametagDepositRepo`): the multiplier by nametags deposited.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.repos.world7.gallery_slot_grade_repo import GallerySlotGradeRepo
from idleonwikibot.repos.world7.nametag_deposit_repo import NametagDepositRepo


class Gallery(Subject):
    """The slot grades' multipliers and the nametag deposits'."""

    # A multiplier is drawn as a percentage of the trophy's bonus. A slot type's
    # name is the wiki's: a note's type= on the notes page.
    grades = Table(
        "grade_rows", key="grade", caption="Showcase Slot Tier", form="table",
        columns=[
            col.note("Slot Type Name", id="type", empty="n/a"),
            col.number("Slot Tier", "grade", id="tier", format="%d", before="Tier "),
            col.number("Trophy Effect", "multiplier", id="effect", format="%g%%", scale=100),
        ],
    )
    nametags = Table(
        "nametag_rows", key="deposited", caption="Nametags deposited",
        columns=[
            col.number("# Deposited", "deposited", format="%d"),
            col.number("Bonus Multi", "multiplier", id="multi", format="%g%%", scale=100),
        ],
    )

    def grade_rows(self) -> list[Any]:
        return list(self.source.repo(GallerySlotGradeRepo).as_list)

    def nametag_rows(self) -> list[Any]:
        return list(self.source.repo(NametagDepositRepo).as_list)
