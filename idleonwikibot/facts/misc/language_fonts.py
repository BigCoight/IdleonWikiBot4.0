"""The fonts the game writes a translated text in.

``_customBlock_LANGUAGEfont`` picks the font for the player's language from an
account option and returns ``getFont(n)`` for one of a few numbers. In those
fonts every character is an ordinary letter of its language. **A character
there is never a picture glyph**, even where the same code point is an icon in
another font (``识`` is Chinese in font 622 and a flame in font 109), so a glyph
map leaves these fonts out.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import literal, matches
from idleonwikibot.core.extract.facts import Block, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model


def read_language_fonts(root: Node, source: bytes) -> Record:
    """``{"fonts": [...]}``, every number the block asks ``getFont`` for, sorted.

    Raises:
        FactNotFound: If the block asks for no font by a number literal.
    """
    fonts: set[int] = set()
    for one in matches(
        root,
        "(call_expression function: (member_expression property: (property_identifier) @get)"
        ' arguments: (arguments . (number) @font .) (#eq? @get "getFont"))',
    ):
        value = literal(one["font"], source)
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise FactNotFound("LANGUAGEfont asks getFont for something other than a number")
        fonts.add(int(value))
    if not fonts:
        raise FactNotFound("LANGUAGEfont asks getFont for no font by number")
    return {"fonts": sorted(fonts)}


class LanguageFontsRecord(Model):
    """The ``language_fonts`` record."""

    fonts: list[int]


LANGUAGE_FONTS = Fact(
    name="language_fonts",
    at=Block("LANGUAGEfont"),
    about="the fonts the game writes a translated text in",
    read=read_language_fonts,
    gives=LanguageFontsRecord,
)
