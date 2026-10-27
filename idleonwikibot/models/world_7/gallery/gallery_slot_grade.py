"""One grade of Gallery slot."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class GallerySlotGrade(Model):
    """A Gallery slot's grade: the multiplier on the trophy it holds.

    Grade 0 is every slot below the first podium slot; the others are podium
    slots, by the podium level that covers them, grade 1 where none does. The
    game names no grade.
    """

    grade: Count
    #: The podium level that gives the grade (``PodiumsOwned_Lv<n>``); `None`
    #: for grades 0 and 1.
    podium_level: Count | None = None
    #: Before ``Gallery("GalleryBonusMulti")``.
    multiplier: Numeric

    class Meta:
        match_on = "grade"

    def render(self) -> str:
        return f"grade {self.grade}: x{self.multiplier:g}"
