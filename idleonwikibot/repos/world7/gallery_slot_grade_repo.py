"""The Gallery's slot grades."""

from __future__ import annotations

from idleonwikibot.facts.world7.gallery_bonuses import GALLERY_BONUSES
from idleonwikibot.models.world7.gallery_slot_grade import GallerySlotGrade
from idleonwikibot.repos.base import Repository

FACT = "gallery_bonuses"


class GallerySlotGradeRepo(Repository[GallerySlotGrade]):
    """``_customblocks.gallery_bonuses``' slot multipliers, keyed by grade, lowest first.

    Grades are numbered by multiplier: the default, the podium chain's last
    value, then each podium level from the lowest.
    """
    category = "Worlds/7"

    def build(self) -> None:
        found = self.fact(GALLERY_BONUSES)
        if found is None:
            return
        grades: list[tuple[float, int | None]] = [
            (found.default, None),
            (found.otherwise, None),
            *sorted((one.multiplier, one.level) for one in found.podiums),
        ]
        for grade, (multiplier, level) in enumerate(grades):
            row = GallerySlotGrade(grade=grade, podium_level=level, multiplier=multiplier)
            self.add(str(grade), row)
