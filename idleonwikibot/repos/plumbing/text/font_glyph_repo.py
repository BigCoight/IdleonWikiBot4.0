"""Every glyph of the game's bitmap fonts, keyed by font and code point."""

from __future__ import annotations

from idleonwikibot.core.extract.game_values import Json, records, whole
from idleonwikibot.facts.plumbing.text.language_fonts import LANGUAGE_FONTS
from idleonwikibot.models.plumbing.text.font_glyph import FontGlyph
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: The section the font pass writes.
FONTS = "_fonts"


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

    sections = (FONTS,)
    place = Place("Text")

    def build(self) -> None:
        if not self.version.has_section(FONTS):
            return
        found = self.fact(LANGUAGE_FONTS)
        skipped = set(found.fonts) if found is not None else set()
        for font in self.version.section_records(FONTS):
            if font["font"] in skipped:
                continue
            for glyph in records(font["glyphs"], f"{FONTS} glyphs"):
                self._add(font, glyph)

    def _add(self, font: dict[str, Json], glyph: dict[str, Json]) -> None:
        try:
            row = FontGlyph.model_validate({
                "font": font["font"],
                "code_point": glyph["id"],
                "character": chr(whole(glyph["id"], f"{FONTS} glyph id")),
                "page": font["page"],
                "x": glyph["x"],
                "y": glyph["y"],
                "width": glyph["width"],
                "height": glyph["height"],
                "x_offset": glyph["xOffset"],
                "y_offset": glyph["yOffset"],
                "advance": glyph["advance"],
            })
        except (KeyError, ValueError) as error:
            self.version.problem(f"{FONTS} font {font.get('font')} glyph {glyph.get('id')}: {error}")
            return
        self.add(glyph_key(row.font, row.code_point), row)
