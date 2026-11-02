"""The audit's edge measure: art resting on a cell's line is a clean cut, art cut through is not."""

from __future__ import annotations

from PIL import Image

from idleonwikibot.core.sprites.audit import Verdict, audit
from idleonwikibot.core.sprites.grid import Grid

RED = (200, 0, 0, 255)


def bodies(columns: int, rows: int, cell: tuple[int, int], inset: int) -> Image.Image:
    """A sheet of solid bodies, each ``inset`` pixels inside its cell on the left, right and top."""
    width, height = cell
    image = Image.new("RGBA", (columns * width, rows * height), (0, 0, 0, 0))
    for row in range(rows):
        for column in range(columns):
            for x in range(column * width + inset, (column + 1) * width - inset):
                for y in range(row * height + inset, (row + 1) * height):
                    image.putpixel((x, y), RED)
    return image


def test_a_clean_sheet_whose_art_tips_touch_the_lines_is_clean() -> None:
    # Catherine's sheet: 5 x 5 cells a little taller than wide, a paw and a hair
    # tip resting on the cell's top and side lines.
    image = bodies(5, 5, (20, 24), 3)
    for row in range(5):
        for column in range(5):
            image.putpixel((column * 20 + 10, row * 24), RED)
            image.putpixel((column * 20 + 19, row * 24 + 12), RED)
    found = audit(image, Grid(5, 5), 23)
    assert found.verdict is Verdict.Clean, found.reasons


def test_a_monster_sliced_down_the_middle_is_still_refused() -> None:
    # Four bodies to a row, cut as five: every line but the outer ones runs through a body.
    image = bodies(4, 4, (30, 26), 2)
    found = audit(image, Grid(5, 4), 20)
    assert found.verdict is Verdict.Suspect
    assert any("runs off" in reason for reason in found.reasons)
