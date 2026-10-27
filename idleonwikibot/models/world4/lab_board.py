"""The Laboratory's mainframe board as its screen lays it out."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class LabRing(Model):
    """The ring the screen draws round jewel ``jewel``: its line-width reach."""

    jewel: Count
    radius: Count
    width: Count
    #: ``#rrggbb``.
    colour: str


class LabBoard(Model):
    """Connection ranges and placements, from the Lab screen's code.

    A node or jewel connects within its fixed range where it has one
    (``node_ranges``, ``jewel_ranges``, by number), else ``base_range`` with no
    bonus. Positions in the data are icon centres; a node's frame is drawn
    ``node_frame`` up and left of it with the icon ``node_inset`` further in, a
    jewel ``jewel_offset`` up and left. The background is attached at
    ``background_y`` on the screen, the Prism at ``prism_y``.
    """

    node_ranges: dict[str, Count] = {}
    jewel_ranges: dict[str, Count] = {}
    base_range: Count
    ring: LabRing
    node_frame: Count
    node_inset: Count
    jewel_offset: Count
    background_y: Count
    prism_y: Count

    def render(self) -> str:
        return f"base range {self.base_range}, {len(self.node_ranges) + len(self.jewel_ranges)} fixed"


class LabBoardSpot(Model):
    """One node or jewel on the mainframe board, where it sits and how far it connects.

    ``x`` and ``y`` are its icon's centre on the board, measured from the
    background's corner (the screen's y less :attr:`LabBoard.background_y`).
    ``range`` is its connection range with no bonus: its fixed range where it
    has one (``fixed``), else the board's base range.
    """

    #: ``node`` or ``jewel``.
    kind: str
    #: The node's number, or the jewel's place in the game's list, from 0.
    number: Count
    name: str
    x: Count
    y: Count
    range: Count
    fixed: bool

    def render(self) -> str:
        return f"{self.kind} {self.name} at {self.x},{self.y}: range {self.range}{' (fixed)' if self.fixed else ''}"
