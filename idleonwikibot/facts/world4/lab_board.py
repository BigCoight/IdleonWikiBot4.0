"""The Laboratory's mainframe board as its screen lays it out.

From the Lab screen's code (``scripts.ActorEvents_548``):

- **Connection ranges**, ``Labb("Dist", "Gem" | "Bonus", i)``: a few jewels and
  nodes have a fixed range (``9 == i || 19 == i ? 80 : 21 == i || ... ? 100``);
  every other is ``Math.floor(80 * (1 + ...) + ...)``, ``base`` with no bonus.
- **The ring** the screen draws when the pointer is on jewel ``ring.jewel``:
  ``e.drawCircle(x, y, radius)`` in the stroke colour and width set before it.
- **Placements**: a node's frame at ``(x - frame, y - frame)`` with its icon
  ``inset`` further in, a jewel's picture at ``(x - jewel, y - jewel)``: the
  data's x and y are the icons' centres. The background layers (``LabBGa0``,
  ``LabBGa1``) are attached at ``(0, backgroundY)``, the Prism at ``(0, prismY)``,
  both before the board's scroll.

Each part is read by a pattern on the canonical tree; a picture's slot is the
number of pushes onto the screen's picture list before it, in its setup.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.one.lab import LabSlots
from idleonwikibot.models.world_4.laboratory.lab_board import LabBoard

LAB_BOARD = Fact(
    name="lab_board",
    at=WHOLE_FILE,
    about="the Laboratory mainframe board's connection ranges, ring and placements",
    read=LabSlots(),
    gives=LabBoard,
)
