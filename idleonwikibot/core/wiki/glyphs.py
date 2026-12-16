"""The game's picture glyphs: what the wiki draws for each, and the files it uploads.

The game writes some icons, labels and pieces of layout as characters of its
bitmap fonts (``识`` is a flame in font 109). ``data.json`` keeps the game's
text as it is; ``Module:GameTable``'s ``glyphs`` replaces each character when a
table is drawn, from ``Module:Glyphs/data.json``. This module is the Python
side of that:

1. **The rules**, from ``overrides/wiki/glyphs.toml``: the font each screen
   writes in, and for each glyph either the text it stands for or the file
   its picture is uploaded as. A glyph is keyed by font and character, never
   by character alone: the same character is another picture in another font.
2. **The pictures**: each icon cut from its font's picture at the rectangle
   `FontGlyphRepo` gives, and a text written wholly in glyphs composed as the
   screen draws it, pen advance by pen advance.
3. **The characters no rule covers**, found in the data pages, so a new
   build's new icon is reported rather than published as a character.

**The same build always gives the same bytes**: nothing drawn depends on the
time, the machine or the order of a dictionary.
"""

from __future__ import annotations

import re
from collections.abc import Iterable
from dataclasses import dataclass
from functools import cache

from PIL import Image

from idleonwikibot.core.wiki.files import ImageIndex, open_picture, png_bytes
from idleonwikibot.core.wiki.world_maps import Picture
from idleonwikibot.models.plumbing.text.font_glyph import FontGlyph
from idleonwikibot.repos._core.overrides import load
from idleonwikibot.repos.plumbing.text.font_glyph_repo import FontGlyphRepo, glyph_key
from idleonwikibot.views.plumbing.glyph_rules import (
    DrawnGlyphRepo,
    DrawnWholeRepo,
    GlyphScreenRepo,
)

#: A character the game's own text never writes as a letter: CJK ideographs and
#: kana, where every glyph font keeps its pictures. A data page holding one that
#: no rule covers holds an icon the wiki cannot draw.
UNDRAWN = re.compile("[぀-ヿ㐀-䶿一-鿿豈-﫿]")


@dataclass(frozen=True, slots=True)
class Glyph:
    """One character of one font, and how the wiki writes it."""

    font: int
    character: str
    #: The text it stands for; ``""`` where the screen never draws it. None for
    #: an icon.
    text: str | None
    #: The wiki file its picture is uploaded as; None for a text glyph.
    file: str | None
    alt: str
    seen: str
    #: Cut to what the glyph draws, without the font cell's margin.
    trim: bool = False
    #: Enlarged this many times, pixel by pixel.
    scale: int = 1


@dataclass(frozen=True, slots=True)
class Whole:
    """A text written wholly in glyphs, drawn as one picture."""

    font: int
    text: str
    file: str
    alt: str
    seen: str


@dataclass(frozen=True, slots=True)
class Rules:
    """``glyphs.toml``, checked."""

    #: The font each screen writes in, by the name a module passes.
    screens: dict[str, int]
    glyphs: tuple[Glyph, ...]
    wholes: tuple[Whole, ...]


@cache
def rules() -> Rules:
    """``glyphs.toml``, checked.

    Raises:
        ValueError: If an entry is neither text nor a file, is both, has a file
            without alt text, quotes no evidence, repeats a font and character,
            or names a file another entry names.
    """
    raw = load("glyphs")
    screens = {str(name): int(font) for name, font in raw.get("screens", {}).items()}
    glyphs = tuple(_glyph(entry) for entry in raw.get("glyph", []))
    wholes = tuple(
        Whole(int(entry["font"]), str(entry["text"]), str(entry["file"]),
              str(entry["alt"]), _seen(entry))
        for entry in raw.get("whole", [])
    )
    keys = [(one.font, one.character) for one in glyphs]
    if len(set(keys)) != len(keys):
        raise ValueError("glyphs.toml answers one font and character twice")
    files = [one.file for one in glyphs if one.file] + [one.file for one in wholes]
    if len(set(files)) != len(files):
        raise ValueError("glyphs.toml names one file for two pictures")
    return Rules(screens, glyphs, wholes)


def icon_file(font: int | None, character: str | None) -> str | None:
    """The wiki file one character of one font is uploaded as, for a page that
    draws the icon itself rather than through a screen's text; ``None`` where
    the game draws no character.

    Raises:
        KeyError: If no rule gives that character of that font a picture.
    """
    if font is None or character is None:
        return None
    for one in rules().glyphs:
        if (one.font, one.character) == (font, character) and one.file is not None:
            return one.file
    raise KeyError(f"glyphs.toml gives font {font} {character!r} no picture")


def _glyph(entry: dict[str, object]) -> Glyph:
    where = f"glyphs.toml font {entry.get('font')} {entry.get('character')!r}"
    text = entry.get("text")
    file = entry.get("file")
    if (text is None) == (file is None):
        raise ValueError(f"{where}: give exactly one of text and file")
    if file is not None and not str(entry.get("alt", "")):
        raise ValueError(f"{where}: an icon needs alt text")
    scale = entry.get("scale", 1)
    if not isinstance(scale, int) or isinstance(scale, bool) or scale < 1:
        raise ValueError(f"{where}: scale is a whole number from 1, not {scale!r}")
    if file is None and ("scale" in entry or "trim" in entry):
        raise ValueError(f"{where}: scale and trim shape an icon's file; a text glyph has none")
    character = str(entry["character"])
    if len(character) != 1:
        raise ValueError(f"{where}: one character, not {len(character)}")
    return Glyph(
        font=int(str(entry["font"])),
        character=character,
        text=None if text is None else str(text),
        file=None if file is None else str(file),
        alt=str(entry.get("alt", "")),
        seen=_seen(entry),
        trim=bool(entry.get("trim", False)),
        scale=scale,
    )


def _seen(entry: dict[str, object]) -> str:
    seen = str(entry.get("seen", ""))
    if not seen:
        raise ValueError(f"glyphs.toml {entry.get('character') or entry.get('text')!r}: no evidence quoted")
    return seen


def missing(drawn: DrawnGlyphRepo, wholes: DrawnWholeRepo, screens: GlyphScreenRepo) -> list[str]:
    """Every rule naming a glyph the build's fonts do not hold, and every glyph font no screen writes in,
    as a sentence.

    A screen's font that lacks a character listed for it is the one sign a screen's font was misread:
    the wrong font draws the wrong picture without any error of its own.
    """
    used = {one.font for one in screens.as_list}
    out: list[str] = []
    for one in drawn.as_list:
        if not one.held:
            out.append(f"font {one.font} has no {one.character!r} (U+{ord(one.character):04X})")
        if one.font not in used:
            out.append(f"font {one.font} has a rule for {one.character!r} but no screen writes in it")
    out += [f"font {one.font} has none of {one.absent!r}, which {one.file} draws" for one in wholes.as_list if one.absent]
    return out


def unmapped(texts: Iterable[tuple[str, str]]) -> list[str]:
    """Every character a data page holds that no rule covers, with where.

    Args:
        texts: ``(page title, page text)`` pairs.
    """
    covered = {one.character for one in rules().glyphs}
    covered |= {c for whole in rules().wholes for c in whole.text}
    out: list[str] = []
    for title, text in texts:
        found = sorted(set(UNDRAWN.findall(text)) - covered)
        if found:
            out.append(f"{title}: no glyph rule for {' '.join(found)}")
    return out


def pictures(images: ImageIndex, repo: FontGlyphRepo) -> list[Picture]:
    """Every icon's file and every whole text's, cut from the build's fonts.

    Raises:
        FileNotFoundError: If the images export lacks a font's picture.
        KeyError: If the build's fonts lack a glyph a rule names.
    """
    out: list[Picture] = []
    for one in rules().glyphs:
        if one.file is None:
            continue
        glyph = _glyph_of(repo, one.font, one.character)
        page = open_picture(images, glyph.page)
        cut = shaped(page.crop((glyph.x, glyph.y, glyph.x + glyph.width, glyph.y + glyph.height)), one)
        how = f"the character {one.character} (U+{ord(one.character):04X}) of font {one.font}"
        out.append(Picture(one.file, png_bytes(cut), (glyph.page,), how, _SOURCE))
    for whole in rules().wholes:
        glyphs = [_glyph_of(repo, whole.font, c) for c in whole.text]
        page = open_picture(images, glyphs[0].page)
        how = f"the text {whole.text} written in font {whole.font}, composed as the screen draws it"
        out.append(Picture(whole.file, png_bytes(compose(page, glyphs)), (glyphs[0].page,), how, _SOURCE))
    return out


def shaped(cut: Image.Image, rule: Glyph) -> Image.Image:
    """``cut`` trimmed to what it draws and enlarged by whole pixels, as ``rule`` asks."""
    if rule.trim and (box := cut.getbbox()) is not None:
        cut = cut.crop(box)
    if rule.scale > 1:
        cut = cut.resize((cut.width * rule.scale, cut.height * rule.scale), Image.Resampling.NEAREST)
    return cut


#: What every glyph picture's upload summary says it came from.
_SOURCE = "cut from the game's bitmap fonts"


def compose(page: Image.Image, glyphs: list[FontGlyph]) -> Image.Image:
    """A line of glyphs as a screen draws it.

    The pen starts at 0 and moves on by each glyph's advance; a glyph is drawn
    at the pen plus its offsets. The picture is exactly as wide and tall as
    what is drawn, so nothing is padded the screen would not show.
    """
    pen = 0
    placed: list[tuple[int, int, Image.Image]] = []
    for glyph in glyphs:
        cut = page.crop((glyph.x, glyph.y, glyph.x + glyph.width, glyph.y + glyph.height))
        placed.append((pen + glyph.x_offset, glyph.y_offset, cut))
        pen += glyph.advance
    left = min(x for x, _, _ in placed)
    top = min(y for _, y, _ in placed)
    right = max(x + cut.width for x, _, cut in placed)
    bottom = max(y + cut.height for _, y, cut in placed)
    out = Image.new("RGBA", (right - left, bottom - top), (0, 0, 0, 0))
    for x, y, cut in placed:
        out.alpha_composite(cut, (x - left, y - top))
    return out


def _glyph_of(repo: FontGlyphRepo, font: int, character: str) -> FontGlyph:
    found = repo.get(glyph_key(font, ord(character)))
    if found is None:
        raise KeyError(f"font {font} has no {character!r} in this build")
    return found


