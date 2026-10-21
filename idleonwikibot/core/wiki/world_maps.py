"""The world maps and their node glyphs, from the game's own pictures.

The world map screen draws one page per world, and this module gives the wiki
the pictures it needs to draw the same page itself:

1. **The background**, ``UImap<w>.png``, which the screen attaches at (75, 27).
   It is published as the game's file, byte for byte, except on World 4, where
   the screen adds The Rift's island, ``UIMap4b.png``, at (741, 33) once quest
   ``Rift_Ripper1`` is complete; that page is composed, with the island on.
2. **The node glyphs.** The screen writes each node as a character of bitmap
   font 106: ``[`` for an area and ``₹`` for a town. Each glyph is cut from the
   font's picture at the rectangle ``font-106.fnt`` gives it.

The nodes themselves are not drawn here: ``Module:AreaMapDisplay`` places a
glyph at each area's position from ``Module:Area/data.json``, so an area a
later build adds needs a data refresh and no new picture.

**Where the screen draws a node.** ``MapDetails[m][2]`` holds the node's x and
y in the screen's coordinates; the screen writes an area's glyph at
(x + 4, y + 5) and a town's at (x + 1, y + 5). :func:`node_at` moves that onto
the picture. These offsets exist only in the screen's code, so they are
constants here, and a test compares them with the bundle's own text.

**The same build always gives the same bytes**: nothing drawn depends on the
time, the machine or the order of a dictionary.
"""

from __future__ import annotations

import io
import json
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path

from PIL import Image

from idleonwikibot.core.wiki.files import ImageIndex
from idleonwikibot.repos.misc.font_glyph_repo import FontGlyphRepo, glyph_key
from idleonwikibot.repos.version import Version

#: The file the bot uploads for each world's map, by world counted from 1. New
#: names: the wiki's older ``<World> World Map.png`` files, which the world
#: articles' infoboxes show, are left as they are (the maintainer's choice).
FILES = {
    1: "Blunder Hills Area Map.png",
    2: "Yum Yum Desert Area Map.png",
    3: "Frostbite Tundra Area Map.png",
    4: "Hyperion Nebula Area Map.png",
    5: "Smolderin' Plateau Area Map.png",
    6: "Spirited Valley Area Map.png",
    7: "Shimmerfin Deep Area Map.png",
}

#: Each world's map's anchor on the Worlds page: the name of the wiki's older
#: map file, which the page's jump links have always used.
ANCHORS = {world: name.replace("Area Map.png", "World Map") for world, name in FILES.items()}

#: A world's background, and where the screen attaches it.
BACKGROUND = "assets/data/UImap{}.png"
BACKGROUND_AT = (75, 27)

#: The pictures a world's page adds over its background once everything is
#: unlocked, each with where the screen attaches it.
LAYERS: dict[int, tuple[tuple[str, tuple[int, int]], ...]] = {
    4: (("assets/data/UIMap4b.png", (741, 33)),),
}

#: The font the nodes are written in.
FONT_ID = 106
FONT = f"assets/graphics/1x/font-{FONT_ID}.png"


@dataclass(frozen=True)
class Glyph:
    """One node glyph: its character, its rectangle in the font, where it goes."""

    #: The character the screen writes.
    character: str
    #: Where the screen writes it, from the node's ``MapDetails`` x and y.
    offset: tuple[int, int]
    #: The wiki's file for it.
    file: str


#: The two glyphs a fully explored map shows.
AREA = Glyph("[", (4, 5), "World Map Area Node.png")
TOWN = Glyph("₹", (1, 5), "World Map Town Node.png")

#: A glyph's rectangle in the font's picture: x, y, width, height.
Box = tuple[int, int, int, int]


def boxes(version: Version) -> dict[str, Box]:
    """Each node glyph's rectangle in the font, by character, as the build's font shipped it.

    Raises:
        KeyError: If the build's font lacks one of the glyphs.
    """
    shipped = FontGlyphRepo.load(version)
    out: dict[str, Box] = {}
    for glyph in (AREA, TOWN):
        one = shipped.get(glyph_key(FONT_ID, ord(glyph.character)))
        if one is None:
            raise KeyError(f"font {FONT_ID} has no glyph {glyph.character!r}")
        out[glyph.character] = (one.x, one.y, one.width, one.height)
    return out


def glyph_for(map_index: int, per_world: int) -> Glyph:
    """The town glyph for a world's first map, the area glyph for the rest.

    The screen tests ``index % 50 == 0``, the first slot of a world's block.
    """
    return TOWN if map_index % per_world == 0 else AREA


def node_at(x: int, y: int, glyph: Glyph) -> tuple[int, int]:
    """The glyph's top-left corner on the picture, for a node at (x, y)."""
    return (
        x + glyph.offset[0] - BACKGROUND_AT[0],
        y + glyph.offset[1] - BACKGROUND_AT[1],
    )


@dataclass(frozen=True)
class Picture:
    """One file for the wiki, and what it was made from."""

    #: The wiki's file name.
    name: str
    png: bytes
    #: The internal asset paths used, in the order they were drawn.
    assets: tuple[str, ...]
    #: How it was made, for the file's description page.
    how: str
    #: Where it comes from, for the upload's summary.
    source: str = "generated from the world map screen's pictures"


def worlds(images: ImageIndex) -> list[Picture]:
    """Every world's background, World 4 with The Rift's island on.

    Raises:
        FileNotFoundError: If the export lacks one of the pictures.
    """
    out: list[Picture] = []
    for world, name in FILES.items():
        key = BACKGROUND.format(world)
        layers = LAYERS.get(world, ())
        if not layers:
            out.append(Picture(name, _bytes(images, key), (key,), "the game's own picture"))
            continue
        picture = _open(images, key)
        for layer, at in layers:
            picture.alpha_composite(_open(images, layer), _onto(at))
        used = (key, *(layer for layer, _ in layers))
        out.append(Picture(name, _png(picture), used, "composed as the world map screen draws it"))
    return out


def glyphs(images: ImageIndex, box_of: Mapping[str, Box]) -> list[Picture]:
    """The area and town node glyphs, cut from the font at the rectangles ``box_of`` gives.

    Raises:
        FileNotFoundError: If the export lacks the font's picture.
    """
    font = _open(images, FONT)
    out: list[Picture] = []
    for glyph in (AREA, TOWN):
        x, y, width, height = box_of[glyph.character]
        cut = font.crop((x, y, x + width, y + height))
        how = f"the character {glyph.character} of the font the world map writes its nodes in"
        out.append(Picture(glyph.file, _png(cut), (FONT,), how))
    return out


def write(pictures: Sequence[Picture], folder: Path, version: str) -> list[Path]:
    """Write each picture and the manifest ``wiki-files --generated`` reads.

    Returns:
        The manifests' paths.
    """
    folder.mkdir(parents=True, exist_ok=True)
    manifests: list[Path] = []
    for one in pictures:
        (folder / one.name).write_bytes(one.png)
        names = ", ".join(f"<code>{asset.rsplit('/', 1)[-1]}</code>" for asset in one.assets)
        entry = {
            "name": one.name,
            "file": one.name,
            "source": one.source,
            "text": (
                f"Generated by IdleonWikiBot from Legends of Idleon {version}: {names}, "
                f"{one.how}."
            ),
        }
        manifest = folder / (Path(one.name).stem + ".json")
        manifest.write_text(json.dumps(entry, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        manifests.append(manifest)
    return manifests


def _bytes(images: ImageIndex, key: str) -> bytes:
    if key not in images.written:
        raise FileNotFoundError(f"{key} is not in the images export {images.root}")
    return (images.root / images.written[key]).read_bytes()


def _open(images: ImageIndex, key: str) -> Image.Image:
    if key not in images.written:
        raise FileNotFoundError(f"{key} is not in the images export {images.root}")
    return Image.open(images.root / images.written[key]).convert("RGBA")


def _onto(at: tuple[int, int]) -> tuple[int, int]:
    """A point in the screen's coordinates, on the picture."""
    return at[0] - BACKGROUND_AT[0], at[1] - BACKGROUND_AT[1]


def _png(picture: Image.Image) -> bytes:
    out = io.BytesIO()
    picture.save(out, format="PNG")
    return out.getvalue()
