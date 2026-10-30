"""The rows of ``overrides/wiki/glyphs``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class GlyphsGlyph(OverrideRow):
    """A row of ``[[glyph]]``."""

    font: int
    character: str
    file: str | None = None
    alt: str | None = None
    seen: str
    text: str | None = None
    trim: bool | None = None
    scale: int | None = None


class GlyphsWhole(OverrideRow):
    """A row of ``[[whole]]``."""

    font: int
    text: str
    file: str
    alt: str
    seen: str


class GlyphsFile(OverrideFile):
    """``overrides/wiki/glyphs``."""

    stem: ClassVar[str] = "glyphs"

    screens: dict[str, int] = {}
    glyph: list[GlyphsGlyph] = []
    whole: list[GlyphsWhole] = []
