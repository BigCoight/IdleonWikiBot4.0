"""The Sailing map, composed from the game's own pictures as its screen draws it.

The Sailing screen draws a fully explored map in three layers, and this module
draws the same three and numbers the islands on top:

1. ``Map_ui.png``, attached at (9, 8). It holds every island but the two newest.
2. The two newest islands, each its own sprite, attached once the island is
   discovered: ``SailingNewIsle0.png`` at (648, 380) for the sixteenth island
   and ``SailingNewIsle1.png`` at (817, 161) for the seventeenth.
3. A dock marker, ``MapPoint.png``, at the end of each discovered island's
   route, offset (-20, -15).

Everything the screen attaches is in the screen's coordinates, so it is moved
by the background's (9, 8) onto the picture. The routes themselves are not
drawn: the screen draws no lines, and a route only moves the boats.

**The island's number goes on its centre, ``IslandInfobox`` columns 3-4**, the
point the screen tests the mouse against. ``IslandInfo``'s column 7 looks like a
position and is not one (see :class:`~idleonwikibot.models.world5.island_info.
IslandInfo`). The number is the island's position in ``IslandInfo`` counted
from 1, drawn in the game's outlined white digits, ``0_wB`` to ``9_wB``.

The placements in the list above exist only in the screen's code, so they are
constants here, and a test compares them with the bundle's own text. **The same
build always gives the same bytes**: nothing drawn depends on the time, the
machine or the order of a dictionary.
"""

from __future__ import annotations

import io
import json
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path

from PIL import Image

from idleonwikibot.core.wiki.files import ImageIndex
from idleonwikibot.models.world5.island_info import IslandInfo

#: The wiki's file for the map.
FILE = "Sailing Map.png"

#: The background, and where the screen attaches it.
BACKGROUND = "assets/data/Map_ui.png"
BACKGROUND_AT = (9, 8)

#: The islands the background does not hold: position in `IslandInfo` (from 0),
#: the sprite, and where the screen attaches it.
NEW_ISLANDS = (
    (15, "assets/data/SailingNewIsle0.png", (648, 380)),
    (16, "assets/data/SailingNewIsle1.png", (817, 161)),
)

#: The dock marker, and its offset from the route's last point.
DOCK = "assets/data/MapPoint.png"
DOCK_OFFSET = (-20, -15)

#: The digits the numbers are drawn in, and the gap between two of them.
DIGIT = "assets/data/{}_wB.png"
DIGIT_GAP = 1


class MissingPlacement(ValueError):
    """An island has no centre or no route end to draw at."""


@dataclass(frozen=True)
class SailingMap:
    """The composed picture and what it was made from."""

    png: bytes
    #: The internal asset paths drawn, in the order they were drawn.
    assets: tuple[str, ...]


def compose(islands: Sequence[IslandInfo], images: ImageIndex) -> SailingMap:
    """Draw the fully explored map with every island numbered.

    Args:
        islands: Every island, in `IslandInfo` order.
        images: The build's images export.

    Raises:
        MissingPlacement: If an island has no centre or no route end; a number
            drawn at a guessed place would be a wrong map that looks right.
        FileNotFoundError: If the export lacks one of the pictures.
    """
    for number, island in enumerate(islands, start=1):
        if None in (island.map_x, island.map_y, island.dock_x, island.dock_y):
            raise MissingPlacement(f"island {number}, {island.name}, has no place on the map")
    used: list[str] = [BACKGROUND]
    picture = _open(images, BACKGROUND)
    for index, sprite, at in NEW_ISLANDS:
        if index < len(islands):
            picture.alpha_composite(_open(images, sprite), _onto(at))
            used.append(sprite)
    dock = _open(images, DOCK)
    used.append(DOCK)
    for island in islands:
        at = (int(island.dock_x or 0) + DOCK_OFFSET[0], int(island.dock_y or 0) + DOCK_OFFSET[1])
        picture.alpha_composite(dock, _onto(at))
    digits = {str(n): _open(images, DIGIT.format(n)) for n in range(10)}
    used += [DIGIT.format(n) for n in range(10)]
    for number, island in enumerate(islands, start=1):
        label = _label(str(number), digits)
        x, y = _onto((int(island.map_x or 0), int(island.map_y or 0)))
        picture.alpha_composite(label, (x - label.width // 2, y - label.height // 2))
    out = io.BytesIO()
    picture.save(out, format="PNG")
    return SailingMap(out.getvalue(), tuple(used))


def write(drawn: SailingMap, folder: Path, version: str) -> Path:
    """Write the picture and the manifest ``wiki-files --generated`` reads.

    Returns:
        The manifest's path.
    """
    folder.mkdir(parents=True, exist_ok=True)
    (folder / FILE).write_bytes(drawn.png)
    digits = {DIGIT.format(n) for n in range(10)}
    pictures = [one.rsplit("/", 1)[-1] for one in drawn.assets if one not in digits]
    names = ", ".join(f"<code>{one}</code>" for one in pictures)
    names += " and the digits <code>0_wB.png</code> to <code>9_wB.png</code>"
    manifest = folder / (Path(FILE).stem + ".json")
    entry = {
        "name": FILE,
        "file": FILE,
        "source": f"generated from the Sailing screen's pictures ({version})",
        "text": (
            f"Generated by IdleonWikiBot from Legends of Idleon {version}, as the "
            f"Sailing screen draws the fully explored map: {names}. Each island is "
            "numbered by its position in <code>IslandInfo</code>, at its "
            "<code>IslandInfobox</code> centre."
        ),
    }
    manifest.write_text(json.dumps(entry, indent=2) + "\n", encoding="utf-8")
    return manifest


def _open(images: ImageIndex, key: str) -> Image.Image:
    if key not in images.written:
        raise FileNotFoundError(f"{key} is not in the images export {images.root}")
    return Image.open(images.root / images.written[key]).convert("RGBA")


def _onto(at: tuple[int, int]) -> tuple[int, int]:
    """A point in the screen's coordinates, on the picture."""
    return at[0] - BACKGROUND_AT[0], at[1] - BACKGROUND_AT[1]


def _label(text: str, digits: dict[str, Image.Image]) -> Image.Image:
    """A number set in the game's digits, bottom-aligned, one pixel apart."""
    glyphs = [digits[one] for one in text]
    width = sum(one.width for one in glyphs) + DIGIT_GAP * (len(glyphs) - 1)
    height = max(one.height for one in glyphs)
    label = Image.new("RGBA", (width, height))
    x = 0
    for glyph in glyphs:
        label.alpha_composite(glyph, (x, height - glyph.height))
        x += glyph.width + DIGIT_GAP
    return label
