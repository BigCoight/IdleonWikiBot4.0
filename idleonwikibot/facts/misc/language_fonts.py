"""The fonts the game writes a translated text in.

``_customBlock_LANGUAGEfont`` picks the font for the player's language from an
account option and returns ``getFont(n)`` for one of a few numbers. In those
fonts every character is an ordinary letter of its language. **A character
there is never a picture glyph**, even where the same code point is an icon in
another font (``识`` is Chinese in font 622 and a flame in font 109), so a glyph
map leaves these fonts out.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import Block, Fact
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.pieces import Each, Pieces
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class LanguageFontsRecord(Model):
    """The ``language_fonts`` record."""

    fonts: list[int]


LANGUAGE_FONTS = Fact(
    name="language_fonts",
    at=Block("LANGUAGEfont"),
    about="the fonts the game writes a translated text in",
    read=Pieces(pieces=(Each("$_.getFont($fonts)", distinct=True),), holes={
                                                         "fonts": Int(),
                                                     }),
    gives=LanguageFontsRecord,
    place=Place("Text"),
)
