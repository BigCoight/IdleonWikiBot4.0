"""LampWish."""

from __future__ import annotations

from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models.world_5.the_caverns.the_lamp.lamp_wish import LampWish
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


def wish_values() -> dict[int, list[float]]:
    """Each wish's per-level values (`LampWish.BONUSES`), by the wish's place."""
    groups = [[float(v) for v in group.split(",")] for group in LampWish.BONUSES.split(";")]
    found = {min(11, 4 + 2 * at): values for at, values in enumerate(groups)}
    found[LampWish.INFINITE_WISH] = [LampWish.INFINITE_PER_LEVEL, LampWish.INFINITE_PER_LEVEL / 4]
    return found


class LampWishRepo(Repository[LampWish]):
    """`LampWishes` in the Lamp's order. Each wish's ``mark_curves`` are its text's
    marks (``{}~`` or ``#$``, in that order) as so much per level of the wish."""

    sections = ("LampWishes",)
    place = Place("The Caverns", "The Lamp")

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = LampWish.from_row(raw)
            except ValueError as error:
                self.version.problem(f"LampWishes row {index}: {error}")
                continue
            self.add(str(row.name), row)
        values = wish_values()
        for at, wish in enumerate(self.as_list):
            text = str(wish.desc)
            for marks in LampWish.MARKS:
                found = [mark for mark in marks if mark in text]
                held = values.get(at, [])
                if found and len(found) <= len(held):
                    wish.mark_curves = {mark: LevelCurve(kind="add", per=held[marks.index(mark)])
                                        for mark in found}
                    break
