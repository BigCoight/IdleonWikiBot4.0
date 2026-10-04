"""Every glyph of the game's bitmap fonts, keyed by font and code point."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.misc.font_glyph import FontGlyph
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

#: The section the font pass writes.
FONTS = "_fonts"

#: The record naming the fonts a translated text is written in.
LANGUAGE_FACT = "language_fonts"


def glyph_key(font: int, code_point: int) -> str:
    """The key a glyph is filed under: ``"109:35782"``."""
    return f"{font}:{code_point}"


class FontGlyphRepo(Repository[FontGlyph]):
    """`_fonts`, one entry per glyph, keyed ``"<font>:<code point>"``.

    **The language fonts are left out.** In the fonts ``LANGUAGEfont`` picks
    every character is an ordinary letter, and there are 5,257 of them on 1.22;
    a glyph map that held them would offer a Chinese character as the picture
    for a code point that is an icon in every other font. A build without the
    ``language_fonts`` record keeps every font and records why.
    """

    sections = (FONTS, FACTS)
    category = "Misc"

    def build(self) -> None:
        if not self.version.has_section(FONTS):
            return
        found = code_fact(self, LANGUAGE_FACT)
        skipped = set(found["fonts"]) if found is not None else set()
        for font in self.version.section(FONTS):
            if font["font"] in skipped:
                continue
            for glyph in font["glyphs"]:
                self._add(font, glyph)

    def _add(self, font: dict[str, Any], glyph: dict[str, Any]) -> None:
        try:
            row = FontGlyph(
                font=font["font"],
                code_point=glyph["id"],
                character=chr(glyph["id"]),
                page=font["page"],
                x=glyph["x"],
                y=glyph["y"],
                width=glyph["width"],
                height=glyph["height"],
                x_offset=glyph["xOffset"],
                y_offset=glyph["yOffset"],
                advance=glyph["advance"],
            )
        except (KeyError, ValueError) as error:
            self.version.problem(f"{FONTS} font {font.get('font')} glyph {glyph.get('id')}: {error}")
            return
        self.add(glyph_key(row.font, row.code_point), row)
