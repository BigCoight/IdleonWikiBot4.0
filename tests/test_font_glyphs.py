"""The bitmap fonts' glyphs: the extract pass, the language-font fact, the repository.

The readers are checked on literal ``.fnt`` text and code written the way the
minified bundle writes it; the repository on sections written to a temporary
directory; the glyphs the wiki draws on build 1.22.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path
from typing import Any

import pytest

from idleonwikibot.core.extract.errors import ExtractionError
from idleonwikibot.core.extract.facts import FactNotFound, read_facts
from idleonwikibot.core.extract.font_pass import read_font
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.misc.language_fonts import LANGUAGE_FONTS
from idleonwikibot.repos.misc.font_glyph_repo import FontGlyphRepo
from idleonwikibot.repos.version import Version

FNT = b"""<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<font>
<info zoom="4.0" face="0" size="16"/>
<common lineHeight="83" base="26" scaleW="512" scaleH="1024" pages="1" packed="0"/>
<pages>
<page id="0" file="font-109.png"/>
</pages>
<chars count="2">
<char character="\xe8\xaf\x86" id="35782" x="138" y="433" width="12" height="13" xoffset="0" yoffset="0" padding="0" xadvance="12" page="0" chnl="0"/>
<char id="32" x="0" y="0" width="0" height="0" xoffset="0" yoffset="0" xadvance="3" page="0" chnl="0"/>
</chars>
</font>
"""


def test_a_font_is_read_with_its_page_and_glyphs_in_code_point_order() -> None:
    font = read_font(109, FNT)
    assert font["font"] == 109
    assert font["page"] == "assets/graphics/1x/font-109.png"
    assert [glyph["id"] for glyph in font["glyphs"]] == [32, 35782]
    assert font["glyphs"][1] == {
        "id": 35782, "x": 138, "y": 433, "width": 12, "height": 13,
        "xOffset": 0, "yOffset": 0, "advance": 12,
    }


def test_a_font_on_two_pages_is_refused() -> None:
    # A rectangle names no page of its own in the record; reading a second
    # page's glyphs as the first's would cut the wrong picture without a sign.
    two = FNT.replace(b'<page id="0" file="font-109.png"/>',
                      b'<page id="0" file="a.png"/><page id="1" file="b.png"/>')
    with pytest.raises(ExtractionError):
        read_font(109, two)


LANGUAGE = (
    b"m._customBlock_LANGUAGEfont=function(){return 3>c.asNumber(a.engine.getGameAttribute"
    b'("OptionsListAccount")[153])?c.getFont(616):3==Math.round(1)?c.getFont(621):'
    b"4==Math.round(1)?c.getFont(622):c.getFont(616)}"
)


def read_language_fonts(source: bytes) -> object:
    """The fact read as the facts pass reads it: pointed at its block."""
    records, refused = read_facts(parse(source), source, (LANGUAGE_FONTS,))
    if refused:
        raise FactNotFound(refused["language_fonts"])
    return records["language_fonts"]


def test_the_language_fonts_are_every_number_the_block_asks_for() -> None:
    assert read_language_fonts(LANGUAGE) == {"fonts": [616, 621, 622]}


def test_a_block_asking_for_no_font_by_number_is_refused() -> None:
    source = b"m._customBlock_LANGUAGEfont=function(){return this._Fonto}"
    with pytest.raises(FactNotFound):
        read_language_fonts(source)


def _glyph(code: int, x: int = 0) -> dict[str, int]:
    return {"id": code, "x": x, "y": 0, "width": 8, "height": 12,
            "xOffset": 0, "yOffset": 0, "advance": 8}


def _repo(tmp_path: Path, facts: dict[str, Any] | None) -> FontGlyphRepo:
    directory = tmp_path / "1.22"
    directory.mkdir()
    fonts = [
        {"font": 33, "page": "assets/graphics/1x/font-33.png", "lineHeight": 16,
         "glyphs": [_glyph(21315, 178)]},
        {"font": 622, "page": "assets/graphics/1x/font-622.png", "lineHeight": 17,
         "glyphs": [_glyph(21315, 236)]},
    ]
    (directory / "_fonts.json").write_text(json.dumps(fonts), encoding="utf-8")
    if facts is not None:
        (directory / "_customblocks.json").write_text(json.dumps(facts), encoding="utf-8")
    repo = FontGlyphRepo(Version("1.22", tmp_path))
    repo.build()
    return repo


def test_a_glyph_is_keyed_by_its_font_and_code_point(tmp_path: Path) -> None:
    repo = _repo(tmp_path, {"language_fonts": {"fonts": [622]}})
    glyph = repo.get("33:21315")
    assert glyph is not None
    assert (glyph.character, glyph.x, glyph.page) == ("千", 178, "assets/graphics/1x/font-33.png")


def test_the_language_fonts_are_left_out(tmp_path: Path) -> None:
    # In font 622 the character is Chinese. Offered as a glyph it would be the
    # picture drawn for a code point that is an x in font 33.
    repo = _repo(tmp_path, {"language_fonts": {"fonts": [622]}})
    assert repo.get("622:21315") is None


def test_build_122_draws_the_sushi_fuel_as_a_flame(extracted: Callable[[str], Version]) -> None:
    repo = FontGlyphRepo(extracted("1.22"))
    repo.build()
    fuel = repo.get("109:35782")
    assert fuel is not None
    assert (fuel.x, fuel.y, fuel.width, fuel.height) == (138, 433, 12, 13)
    assert repo.get("622:35782") is None
