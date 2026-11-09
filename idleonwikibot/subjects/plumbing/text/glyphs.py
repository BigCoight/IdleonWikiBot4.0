"""``Module:Glyphs/data.json``: what the wiki draws for each of the game's picture glyphs.

``Module:GameTable``'s ``glyphs`` reads it. ``screens`` names the font each screen writes in, by the
name a module passes; ``fonts`` holds, per font, each glyph's ``text`` (an ordinary letter or word;
empty where the screen never draws it) or its ``file`` and ``alt`` (an icon); ``wholes`` holds each
text written wholly in glyphs, drawn as one picture.

The rules are ``overrides/wiki/glyphs.toml``'s (`DrawnGlyphRepo`). **A rule whose glyph this build's
fonts do not hold is left out**: drawing a file cut from an earlier build for a character the game no
longer draws that way would publish a picture the game does not show.
"""

from __future__ import annotations

from idleonwikibot.core.wiki import declare as d
from idleonwikibot.views.plumbing import glyph_rules as rules


class Glyphs(d.Subject):
    """``Module:Glyphs/data.json``'s keys: Module:GameTable reads them by name, and the page has no tables."""

    place = d.Place("Text")

    screens = d.Keyed(rules.GlyphScreenRepo, key="screen", value="font")
    fonts = d.Keyed(rules.DrawnGlyphRepo, key=("font", "character"), where="held", order="font", hidden=("held",))
    wholes = d.Keyed(rules.DrawnWholeRepo, key="text", where="held", hidden=("font", "absent", "held"))
