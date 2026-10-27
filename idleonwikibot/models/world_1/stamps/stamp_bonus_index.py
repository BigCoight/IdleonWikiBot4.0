"""One entry of a stamp book's list of bonus keys."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class StampBonusIndex(Model):
    """A bonus keyword a stamp book can point at, and its position.

    The keyword is the game's own internal effect id -- ``BaseDmg``,
    ``spelunkeff`` -- and is left exactly as shipped: it is a machine id rather
    than prose, and title-casing it would publish ``Basedmg``.

    **The lists are not one entry per stamp.** ``StampBonusIndex`` holds 22, 55
    and 28 keys against ``StampDescriptions``' 44, 57 and 27 lines, so anything
    joining the two by position is lining up two different things.
    """

    #: Which stamp book this list belongs to, named from
    #: ``overrides/tables/item_tables.toml`` by position.
    book: str
    #: Position in the book's list. This is the number a stamp points at.
    index: Count
    bonus: str

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return f"{self.book} {self.index}: {self.bonus}"
