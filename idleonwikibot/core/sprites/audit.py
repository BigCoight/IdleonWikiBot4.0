"""Whether a sheet was cut cleanly, measured rather than eyeballed.

The grid is the one thing about a sprite sheet the game does not ship, so it is
the one thing that can be wrong -- and a wrong grid does not fail. It produces
549 files, every one of which opens, some of which are a monster sliced down the
middle. Nothing else in the pipeline would say so.

This says so, and **it is also what chooses the grid**. :mod:`sprites.grid`
narrows a sheet to the divisions that are structurally possible; this picks the
one whose cut looks most like the cuts known to be right, and then reports how
well that came out. Selecting and checking against one measured envelope is
deliberate: two sets of thresholds would drift apart, and the pair that
disagreed would be the one nobody noticed.

Four things are measured about a cut, and compared with the **envelope of
twenty cuts that are known to be right** -- the grids somebody had
previously worked out by hand for these same sheets, which are the only ground
truth this project has:

=========================  ================  =========================================
measure                    known-good range  what being outside it means
=========================  ================  =========================================
non-bottom edges touched   0.00 .. 0.24      art running off the side or top of a cell,
per frame                                    which is what a grid one column out does
blank frames               0.00              a frame the game says exists with nothing
                                             drawn in it
frame aspect ratio         0.82 .. 1.75      a cell 5 pixels wide, or 12 times taller
                                             than it is wide
largest frame vs median    1.00 .. 1.60      one frame far bigger than its neighbours,
                                             which is two monsters in one cell
=========================  ================  =========================================

The bottom edge is deliberately not counted. A monster stands on the floor of
its cell, so art touching the bottom is the normal case and counting it would
call every correct cut suspect.

**A verdict is not proof.** Twenty samples is a narrow base and they are all
world-6 and rift monsters, so a genuinely long monster can fall outside the
aspect band and be cut perfectly. What :attr:`Verdict.suspect` claims is exactly
what it says -- this cut does not look like the cuts known to be right -- and the
report ranks by how far outside, so the worst are the ones to look at first. The
fix is to look at the sheet and write the grid into
``overrides/sprites/sprite_grids.toml``, which always wins.
"""

from __future__ import annotations

import statistics
from dataclasses import dataclass
from enum import StrEnum

from PIL import Image

from idleonwikibot.core.sprites.grid import Grid, candidates
from idleonwikibot.overrides.constants import bot_parameter

#: The envelope, measured over the twenty hand-worked grids. Each is the worst
#: value any of those twenty produced, not a number picked to look round.
MAX_EDGES = 0.24
MAX_BLANK = 0.0
#: Catherine's 5 x 5 cells (58 x 70) are 0.829: a tall companion, cut right.
MIN_ASPECT, MAX_ASPECT = 0.82, 1.75
MAX_SPREAD = 1.60

#: The share of a cell edge the art must cover to count as running off it. A
#: grid one column out cuts through a body: on 1.25 every such cut of a monster
#: covered 0.235 of an edge or more, while Catherine's clean companion sheet
#: touches at most 0.057 -- a hair tip or a paw resting on the line. The
#: narrowest share that passes her moves no monster's chosen grid.
RUN_OFF = bot_parameter(0.06, why="the narrowest edge share that passes a clean sheet's tips and moves no grid")


class Verdict(StrEnum):
    """How a cut compares with the ones known to be right."""

    #: Inside the envelope on every measure.
    Clean = "clean"
    #: Outside it on at least one. Worth a human's eyes, not proof of a fault.
    Suspect = "suspect"


@dataclass(frozen=True, slots=True)
class Audit:
    """What one cut measured."""

    verdict: Verdict
    #: Non-bottom cell edges the art touches, per frame.
    edges: float
    #: Share of frames with nothing drawn in them.
    blank: float
    #: Frame width over frame height.
    aspect: float
    #: Largest frame's drawn area over the median frame's.
    spread: float
    #: Which measures fell outside the envelope, in the order they are listed.
    reasons: tuple[str, ...] = ()

    @property
    def distance(self) -> float:
        """How far outside the envelope, for ranking the report.

        A single number over four measures of different units, so it is only
        ever a sort key -- it is not reported as though it meant something on
        its own.
        """
        aspect = max(
            0.0, MIN_ASPECT - self.aspect, self.aspect - MAX_ASPECT
        ) / MAX_ASPECT
        return (
            max(0.0, self.edges - MAX_EDGES)
            + max(0.0, self.blank - MAX_BLANK)
            + aspect
            + max(0.0, self.spread - MAX_SPREAD) / MAX_SPREAD
        )


def audit(sheet: Image.Image, grid: Grid, frames: int) -> Audit:
    """Measure one cut against the envelope of the cuts known to be right."""
    alpha = sheet.getchannel("A")
    width, height = sheet.size
    frame_width, frame_height = width // grid.columns, height // grid.rows
    touched = 0
    blank = 0
    areas: list[int] = []
    for box in grid.boxes(sheet.size, frames):
        cell = alpha.crop(box)
        drawn = cell.getbbox()
        if drawn is None:
            blank += 1
            continue
        areas.append((drawn[2] - drawn[0]) * (drawn[3] - drawn[1]))
        touched += _runs_off(cell.crop((0, 0, frame_width, 1)))
        touched += _runs_off(cell.crop((0, 0, 1, frame_height)))
        touched += _runs_off(cell.crop((frame_width - 1, 0, frame_width, frame_height)))
    edges = touched / frames if frames else 0.0
    empty = blank / frames if frames else 0.0
    aspect = frame_width / frame_height if frame_height else 0.0
    spread = max(areas) / statistics.median(areas) if areas else 0.0

    reasons: list[str] = []
    if edges > MAX_EDGES:
        reasons.append(f"art runs off {edges:.2f} cell edges per frame")
    if empty > MAX_BLANK:
        reasons.append(f"{empty:.0%} of the frames are empty")
    if not MIN_ASPECT <= aspect <= MAX_ASPECT:
        reasons.append(f"a frame is {aspect:.2f} times as wide as it is tall")
    if spread > MAX_SPREAD:
        reasons.append(f"the largest frame is {spread:.1f}x the median")
    return Audit(
        verdict=Verdict.Suspect if reasons else Verdict.Clean,
        edges=edges,
        blank=empty,
        aspect=aspect,
        spread=spread,
        reasons=tuple(reasons),
    )


def _runs_off(edge: Image.Image) -> bool:
    """Whether the art covers more than :data:`RUN_OFF` of one cell edge (an alpha strip)."""
    area = edge.width * edge.height
    return area - edge.histogram()[0] > RUN_OFF * area


def choose(
    sheet: Image.Image, frames: int, height_of_monster: int = 0
) -> Grid | None:
    """The division of this sheet whose cut looks most like a real one.

    Args:
        sheet: The whole sprite sheet.
        frames: How many frames the resource table says the animation has.
        height_of_monster: ``MonsterDefinitions``' own figure. It only ever
            breaks a tie -- it gives the right frame height for 140 of 223
            sheets and fails quietly on the rest, so it sits below the pixel
            evidence rather than above it.

    Returns:
        ``None`` where no division is possible at all, which is 21 of 231 sheets
        on 1.20a. Those get no GIF rather than a wrong one.

    **Verified against the twenty grids somebody had worked out by hand for
    these same sheets: 20 of 20.** That is the whole of the ground truth this
    project has, and it is a narrow one -- all world-6 and rift monsters -- so
    the envelope those twenty describe is used to rank rather than to refuse.
    """
    possible = candidates(sheet, frames)
    if not possible:
        return None
    return min(
        possible,
        key=lambda grid: (
            audit(sheet, grid, frames).distance,
            0 if _agrees(sheet, grid, height_of_monster) else 1,
            abs(grid.columns - grid.rows),
            -grid.columns,
        ),
    )


def _agrees(sheet: Image.Image, grid: Grid, height_of_monster: int) -> bool:
    """Whether this grid's frame height is the one the game states."""
    return bool(height_of_monster) and sheet.size[1] // grid.rows == height_of_monster
