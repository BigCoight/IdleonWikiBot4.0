"""``Module:Glyphs/data.json``: what the wiki draws for each of the game's picture glyphs.

``Module:GameTable``'s ``glyphs`` reads it. ``screens`` names the font each
screen writes in, by the name a module passes; ``fonts`` holds, per font, each
glyph's ``text`` (an ordinary letter or word; empty where the screen never
draws it) or its ``file`` and ``alt`` (an icon); ``wholes`` holds each text
written wholly in glyphs, drawn as one picture.

The rules are ``overrides/wiki/glyphs.toml``'s (:mod:`core.wiki.glyphs`). **A
rule whose glyph this build's fonts do not hold is left out**: drawing a file
cut from an earlier build for a character the game no longer draws that way
would publish a picture the game does not show.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki import glyphs
from idleonwikibot.core.wiki.data_page import NOTICE
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.text.font_glyph_repo import FontGlyphRepo, glyph_key


def _payload(source: Source, version: str) -> dict[str, Any]:
    """Each screen's font, and each glyph's text or picture."""
    repo = source.repo(FontGlyphRepo)
    rules = glyphs.rules()
    fonts: dict[str, dict[str, dict[str, Any]]] = {}
    for one in rules.glyphs:
        if repo.get(glyph_key(one.font, ord(one.character))) is None:
            continue
        drawn: dict[str, Any] = {"text": one.text} if one.file is None else {"file": one.file, "alt": one.alt}
        fonts.setdefault(str(one.font), {})[one.character] = drawn
    wholes = {
        whole.text: {"file": whole.file, "alt": whole.alt}
        for whole in rules.wholes
        if all(repo.get(glyph_key(whole.font, ord(c))) is not None for c in whole.text)
    }
    return {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "screens": dict(sorted(rules.screens.items())),
        "fonts": {font: fonts[font] for font in sorted(fonts, key=int)},
        "wholes": wholes,
    }


class Glyphs(Subject):
    """``Module:Glyphs/data.json``'s keys as they stand: Module:GameTable reads them by
    name, and the page has no tables."""

    place = Place("Text")

    def module_keys(self) -> dict[str, Any]:
        found = _payload(self.source, self.version)
        found.pop("_generated", None)
        return found
