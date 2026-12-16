"""What the wiki draws for each of the game's picture glyphs: ``glyphs.toml``'s rules, each against the
build's fonts (`FontGlyphRepo`).

A rule names a glyph by font and character; ``held`` says whether this build's fonts hold it. The
data page carries only the held ones (a file cut from an earlier build, drawn for a character the game
no longer draws that way, would publish a picture the game does not show); :func:`missing` reports the
others (``core.wiki.glyphs.missing``), the one sign a screen's font was misread.
"""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models.overrides.wiki.glyphs import GlyphsFile
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.view import View
from idleonwikibot.repos.plumbing.text.font_glyph_repo import FontGlyphRepo, glyph_key


class GlyphScreen(Model):
    """The font a screen writes in, by the name a module passes."""

    screen: str
    font: int


class DrawnGlyph(Model):
    """One rule: a character of one font, and its text (an ordinary letter or word; empty where the
    screen never draws it) or its icon's file and alt text."""

    font: int
    character: str
    text: str | None = None
    file: str | None = None
    alt: str | None = None
    held: bool


class DrawnWhole(Model):
    """A text written wholly in glyphs, drawn as one picture; ``absent`` holds its characters the
    build's font lacks."""

    font: int
    text: str
    file: str
    alt: str
    absent: str
    held: bool


class GlyphScreenRepo(View[GlyphScreen]):
    """``glyphs.toml``'s screens, by name."""

    place = Place("Text")

    def build(self) -> None:
        for screen, font in sorted(override_file(GlyphsFile).screens.items()):
            self.add(screen, GlyphScreen(screen=screen, font=font))


class DrawnGlyphRepo(View[DrawnGlyph]):
    """``glyphs.toml``'s glyphs in its order, each held or not by the build's fonts."""

    fonts: FontGlyphRepo
    place = Place("Text")

    def build(self) -> None:
        for one in override_file(GlyphsFile).glyph:
            held = self.fonts.get(glyph_key(one.font, ord(one.character))) is not None
            row = (DrawnGlyph(font=one.font, character=one.character, text=one.text, held=held) if one.file is None
                   else DrawnGlyph(font=one.font, character=one.character, file=one.file, alt=one.alt, held=held))
            self.add(glyph_key(one.font, ord(one.character)), row)


class DrawnWholeRepo(View[DrawnWhole]):
    """``glyphs.toml``'s whole texts, each with the characters the build's font lacks."""

    fonts: FontGlyphRepo
    place = Place("Text")

    def build(self) -> None:
        for one in override_file(GlyphsFile).whole:
            absent = "".join(sorted({c for c in one.text if self.fonts.get(glyph_key(one.font, ord(c))) is None}))
            self.add(one.text, DrawnWhole(font=one.font, text=one.text, file=one.file, alt=one.alt, absent=absent,
                                          held=not absent))
