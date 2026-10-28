"""What Research's grid squares are filled with, from the game's code."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class ResearchGridArctis(Model):
    """The square whose text is one of two sentences, by whether a companion is owned.

    ``owned`` is drawn when companion ``companion`` is owned, ``other`` when
    not; owning it with the square levelled raises every grid bonus by
    ``all_bonus`` percent.
    """

    square: int
    companion: int
    owned: str
    other: str
    all_bonus: int


class MenagerieLegendTalents(Model):
    """Legend Talents whose Max LV rises by ``levels`` with the Menagerie unlock ``unlock``."""

    unlock: int
    levels: int
    talents: list[int]


class ResearchGridFills(Model):
    """Constants of ``_customBlock_ResearchStuff`` (``facts.world_7.research.research_grid_fills``).

    ``dollar_scales`` maps a square to the number its ``$`` is per level; any
    other square's ``$`` follows a save. ``legend_talents`` maps a square to
    the Legend Talents (by index) whose Max LV rises by the square's level.
    """

    dollar_scales: dict[str, int]
    legend_talents: dict[str, list[int]]
    arctis: ResearchGridArctis
    #: Absent before the Menagerie.
    menagerie_legend_talents: MenagerieLegendTalents | None = None
    #: Squares to a row, and squares in all; square ``n`` is in column
    #: ``n % width`` and row ``n // width``.
    width: int
    size: int

    def render(self) -> str:
        return f"Research grid fills: $ per level on {sorted(self.dollar_scales)}"
