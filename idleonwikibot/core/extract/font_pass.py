"""The bitmap fonts: every glyph's rectangle on its font's picture.

The game writes its text in BMFont bitmap fonts, a pair of files per font:
``assets/graphics/1x/font-<n>.fnt`` maps a character's code point to a
rectangle on ``font-<n>.png``. **Some characters are pictures, not letters.**
A screen writes an icon, a label or a piece of a frame as a character of the
font it draws in -- ``识`` is a flame in font 109 -- so the text the data holds
carries characters a reader of the data cannot see.

**A glyph belongs to its font.** The same character is a different picture in
every font that holds it (``千`` is the word "MISC" in font 109 and an ``x`` in
font 33), so a record is a font and its glyphs, never a character on its own.

The pak stores each ``.fnt`` gzipped, as it stores the data tables. The font is
numbered by its file name, which is the number the code's ``getFont(n)`` asks
for. Failed rather than raised, like the other pak-read sections: a bundle
handed over without its ``default.pak`` costs this section, not the extraction.
"""

from __future__ import annotations

import gzip
import json
import re
import xml.etree.ElementTree as ElementTree
from pathlib import Path
from typing import Any

from idleonwikibot.core.extract.errors import ExtractionError
from idleonwikibot.core.extract.manifest import Asset, read_manifest
from idleonwikibot.core.extract.pak import Pak
from idleonwikibot.core.extract.report import SectionResult

#: Every font's glyphs, beside the game's own sections.
FONTS_SECTION = "_fonts"

#: A font's metrics file, and the number it is asked for by.
FONT_FILE = re.compile(r"^assets/graphics/1x/font-(\d+)\.fnt$")

#: A glyph's attributes as the ``.fnt`` names them, and the key each is written
#: under.
GLYPH_FIELDS = {
    "id": "id",
    "x": "x",
    "y": "y",
    "width": "width",
    "height": "height",
    "xoffset": "xOffset",
    "yoffset": "yOffset",
    "xadvance": "advance",
}

#: The two bytes a gzip stream starts with. The pak gzips each ``.fnt``; a font
#: stored plain is read as it is.
GZIP = bytes((0x1F, 0x8B))

#: What a font that cannot be read can raise.
BROKEN = (ExtractionError, OSError, EOFError, ElementTree.ParseError, KeyError, ValueError)


def font_pass(
    source: bytes, destination: Path, indent: int, pak: Pak | None
) -> list[SectionResult]:
    """Write every font's glyphs, by font number.

    Args:
        source: The bundle, for the asset manifest.
        destination: The version's section directory.
        indent: JSON indentation.
        pak: The packed asset blob. Without it there is nothing to read.
    """
    result = SectionResult(
        name=FONTS_SECTION, owner="BitmapFonts", module=None, offset=0, status="extracted"
    )
    try:
        assets = read_manifest(source)
        if pak is None or not pak.matches(assets):
            raise ExtractionError("no default.pak matching this bundle's manifest")
        fonts = [
            _font(int(found.group(1)), asset, pak)
            for asset in assets
            if (found := FONT_FILE.match(asset.id))
        ]
    except BROKEN as error:
        result.status = "failed"
        result.error = f"{type(error).__name__}: {str(error).splitlines()[0]}"
        return [result]
    fonts.sort(key=lambda font: int(font["font"]))
    (destination / f"{FONTS_SECTION}.json").write_text(
        json.dumps(fonts, indent=indent, ensure_ascii=False), encoding="utf-8"
    )
    result.entries = len(fonts)
    return [result]


def _font(number: int, asset: Asset, pak: Pak) -> dict[str, Any]:
    """One font, read from the pak."""
    packed = pak.read(asset)
    return read_font(number, gzip.decompress(packed) if packed[:2] == GZIP else packed)


def read_font(number: int, text: bytes) -> dict[str, Any]:
    """One font: its number, its picture and its glyphs in code-point order.

    Args:
        number: The font's number, from its file name.
        text: The ``.fnt`` file, decompressed.

    Raises:
        ExtractionError: If the font names more than one page; every font the
            game has shipped has one, and a glyph's rectangle means nothing
            without knowing which page it is on.
    """
    root = ElementTree.fromstring(text)
    pages = root.findall("pages/page")
    if len(pages) != 1:
        raise ExtractionError(f"font {number} names {len(pages)} pages, not one")
    common = root.find("common")
    glyphs = [
        {key: int(char.attrib[name]) for name, key in GLYPH_FIELDS.items()}
        for char in root.findall("chars/char")
    ]
    glyphs.sort(key=lambda glyph: glyph["id"])
    return {
        "font": number,
        "page": f"assets/graphics/1x/{pages[0].attrib['file']}",
        "lineHeight": int(common.attrib["lineHeight"]) if common is not None else None,
        "glyphs": glyphs,
    }
