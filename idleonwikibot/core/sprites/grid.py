"""Which divisions of a sprite sheet are *possible*.

The frame count is in ``resources.mbs`` and the sheet's size is in the picture,
and this module works the rows and columns out from the two. ``HeightOfMonster``
looked like the answer and is not; it gives the right frame height for 140 of
223 sheets and fails quietly on the rest.

**The record declares the grid and nothing reads it yet.** Each animation
carries ``across`` and ``down`` (:mod:`extract.mbs_resources`), and they
reproduce all 76 grids a person had counted off the pictures by hand. Taking
them would retire this module, :mod:`sprites.audit` and the override file
together, so what stands is that the grid is derived here today -- not that the
game withholds it.

Derived from the picture, then. This module does the half that is
structural -- what the sheet *could* be divided into -- and
:mod:`sprites.audit` does the half that is judgement, because the two are
different kinds of claim and keeping them apart is what stops the second one
quietly widening.

A division is possible when all three hold, and the frame count is what makes
them bite:

* the sheet divides evenly -- ``width % columns == 0`` and ``height % rows == 0``;
* the grid holds the frames with no wholly empty trailing row:
  ``frames <= columns * rows < frames + columns``;
* **every cell after the last frame is fully transparent.** This is the strong
  one. A grid one column too wide puts half of frame 5 into cell 6, so the
  padding stops being empty and the candidate is refused.

Frames are laid out in reading order, left to right and then down. Column-major
was measured as an alternative and explains exactly one sheet of 231 -- a 50x30
one -- while row-major explains all twenty known-correct grids, so it is not
worth the second interpretation of every sheet.

Some sheets have no possible division at all: 21 of 231 on 1.20a. They get no
GIF. Picking the least-bad grid instead produces an animation of a monster cut
down the middle: a wrong answer that looks like an answer, in pictures instead
of names.
"""

from __future__ import annotations

from dataclasses import dataclass

from PIL import Image

#: Most columns or rows a sheet may be divided into. Sprite 2's largest real
#: grid is 7x7; the cap keeps the search over a 900-pixel sheet finite rather
#: than considering a grid of one-pixel frames.
MAX_DIVISIONS = 40


@dataclass(frozen=True, slots=True)
class Grid:
    """A sheet's layout: how many frames across and down."""

    columns: int
    rows: int

    @property
    def cells(self) -> int:
        return self.columns * self.rows

    def boxes(
        self, size: tuple[int, int], frames: int
    ) -> list[tuple[int, int, int, int]]:
        """The crop box of each frame, in reading order."""
        width, height = size
        frame_width, frame_height = width // self.columns, height // self.rows
        found = []
        for index in range(frames):
            row, column = divmod(index, self.columns)
            left, top = column * frame_width, row * frame_height
            found.append((left, top, left + frame_width, top + frame_height))
        return found


def candidates(sheet: Image.Image, frames: int) -> list[Grid]:
    """Every division of this sheet that could hold exactly these frames.

    Ordered by columns then rows, which is arbitrary but stable -- choosing
    between them is :func:`sprites.audit.choose`'s job and needs the evidence
    this module deliberately does not have.

    Empty when none fits, which is the honest answer for a sheet that is not a
    grid of the size the frame count claims.
    """
    width, height = sheet.size
    alpha = sheet.getchannel("A")
    found: list[Grid] = []
    for columns in _divisors(width):
        for rows in _divisors(height):
            cells = columns * rows
            if not frames <= cells < frames + columns:
                continue
            grid = Grid(columns, rows)
            if any(_used(alpha, grid, sheet.size, k) for k in range(frames, cells)):
                continue
            found.append(grid)
    return found


def _divisors(length: int) -> list[int]:
    return [n for n in range(1, min(length, MAX_DIVISIONS) + 1) if length % n == 0]


def _used(alpha: Image.Image, grid: Grid, size: tuple[int, int], index: int) -> bool:
    """Whether the cell at this position has anything drawn in it.

    ``getbbox()`` on the alpha channel, which is the whole of what the OpenCV
    contour pass in the tool this replaces was doing -- and the reason none of
    this needs a second dependency.
    """
    width, height = size
    frame_width, frame_height = width // grid.columns, height // grid.rows
    row, column = divmod(index, grid.columns)
    left, top = column * frame_width, row * frame_height
    box = (left, top, left + frame_width, top + frame_height)
    return alpha.crop(box).getbbox() is not None
