"""One character of one of the game's bitmap fonts."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class FontGlyph(Model):
    """Where a font draws one character, from the font's ``.fnt``.

    The rectangle is on the font's own picture, :attr:`page`. A screen that
    writes this character in this font draws exactly that rectangle, moved by
    the offsets, and moves its pen on by :attr:`advance`. **The same character
    in another font is another glyph**: a picture glyph (an icon written as a
    character) is identified by its font and its code point together.
    """

    #: The font's number, as the code asks for it with ``getFont(n)``.
    font: int
    code_point: int
    character: str
    #: The font's picture, as an internal asset path.
    page: str
    x: int
    y: int
    width: int
    height: int
    x_offset: int
    y_offset: int
    advance: int

    def render(self) -> str:
        return f"font {self.font} U+{self.code_point:04X}"

    class Meta:
        hide = ("code_point",)


class GlyphRecord(Model):
    """One glyph of a font as the font pass writes it, under the ``.fnt`` file's own names."""

    id: int
    x: int
    y: int
    width: int
    height: int
    x_offset: int
    y_offset: int
    advance: int


class FontRecord(Model):
    """One bitmap font as the font pass writes it (``_fonts``): its number, its picture and its glyphs."""

    font: int
    page: str
    line_height: int
    glyphs: list[GlyphRecord]
