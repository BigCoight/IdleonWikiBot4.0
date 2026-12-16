"""The wiki's side of the game's picture glyphs: the rules, the data page, the pictures.

The rules are `overrides/wiki/glyphs.toml` itself; the page and the pictures are
built from fonts written to a temporary directory, and checked on build 1.22.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path

import pytest
from PIL import Image

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki import glyphs
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models.plumbing.text.font_glyph import FontGlyph
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.plumbing.text.glyphs import Glyphs
from idleonwikibot.views.plumbing.glyph_rules import (
    DrawnGlyphRepo,
    DrawnWholeRepo,
    GlyphScreenRepo,
)


def test_every_rule_is_text_or_a_file_with_alt_text() -> None:
    for one in glyphs.rules().glyphs:
        assert (one.text is None) != (one.file is None), one
        if one.file is not None:
            assert one.alt and one.file.endswith("Text Icon.png"), one


def test_a_rule_that_is_both_text_and_a_file_is_refused() -> None:
    with pytest.raises(ValueError):
        glyphs._glyph({"font": 109, "character": "识", "text": "x", "file": "A.png",
                       "alt": "a", "seen": "s"})


def test_a_rule_without_evidence_is_refused() -> None:
    with pytest.raises(ValueError):
        glyphs._glyph({"font": 109, "character": "识", "text": "x"})


def test_every_glyph_font_is_a_screen_font() -> None:
    # A rule for a font no screen writes in is never drawn: the module asks by
    # screen, and the screen's font picks the rules.
    screens = set(glyphs.rules().screens.values())
    assert {one.font for one in glyphs.rules().glyphs} <= screens
    assert {one.font for one in glyphs.rules().wholes} <= screens


def test_a_character_no_rule_covers_is_reported_with_its_page() -> None:
    found = glyphs.unmapped([("Module:A/data.json", "+1 识 and 酿"), ("Module:B/data.json", "plain")])
    assert found == ["Module:A/data.json: no glyph rule for 酿"]


def _glyph(code: int, x: int, advance: int, y_offset: int = 0) -> FontGlyph:
    return FontGlyph(font=1, code_point=code, character=chr(code), page="p", x=x, y=0,
                     width=2, height=2, x_offset=0, y_offset=y_offset, advance=advance)


def test_a_whole_text_is_composed_pen_advance_by_pen_advance() -> None:
    page = Image.new("RGBA", (4, 2), (0, 0, 0, 0))
    page.putpixel((0, 0), (255, 0, 0, 255))
    page.putpixel((2, 1), (0, 0, 255, 255))
    drawn = glyphs.compose(page, [_glyph(65, 0, 3), _glyph(66, 2, 2, y_offset=1)])
    # Two glyphs two wide, the second three along and one down: 5 x 3.
    assert drawn.size == (5, 3)
    assert drawn.getpixel((0, 0)) == (255, 0, 0, 255)
    assert drawn.getpixel((3, 2)) == (0, 0, 255, 255)


def _fonts(tmp_path: Path, held: list[int]) -> Source:
    directory = tmp_path / "1.22"
    directory.mkdir()
    fonts = [{"font": 109, "page": "assets/graphics/1x/font-109.png", "lineHeight": 16,
              "glyphs": [{"id": code, "x": 0, "y": 0, "width": 8, "height": 8,
                          "xOffset": 0, "yOffset": 0, "advance": 8} for code in held]}]
    (directory / "_fonts.json").write_text(json.dumps(fonts), encoding="utf-8")
    return Source.for_version(Version("1.22", tmp_path))


def _page(source: Source) -> dict[str, dict[str, Json]]:
    """The page's maps by key."""
    return {key: value for key, value in Glyphs(source, "1.22").payload().items() if isinstance(value, dict)}


def test_the_page_draws_an_icon_by_file_and_a_letter_by_text(tmp_path: Path) -> None:
    page = _page(_fonts(tmp_path, [ord("识"), ord("潤")]))
    assert page["screens"]["Sushi Station"] == 109
    assert page["fonts"] == {"109": {"识": {"file": "Sushi Fuel Text Icon.png", "alt": "Fuel"}, "潤": {"text": "&"}}}


def test_a_rule_whose_glyph_the_build_lacks_is_left_off_the_page(tmp_path: Path) -> None:
    # A file cut from an earlier build, drawn for a character this build no
    # longer draws that way, would publish a picture the game does not show.
    page = _page(_fonts(tmp_path, [ord("潤")]))
    assert page["fonts"] == {"109": {"潤": {"text": "&"}}}


def test_holds_every_glyph_a_rule_names(newest: Callable[[], Version]) -> None:
    # The rules are today's, so the build that must hold every glyph they name is the newest.
    version = newest()
    assert glyphs.missing(DrawnGlyphRepo.load(version), DrawnWholeRepo.load(version), GlyphScreenRepo.load(version)) == []


def test_an_icon_is_trimmed_to_what_it_draws_and_enlarged_by_whole_pixels() -> None:
    cell = Image.new("RGBA", (5, 4), (0, 0, 0, 0))
    cell.putpixel((1, 1), (255, 0, 0, 255))
    cell.putpixel((2, 2), (0, 0, 255, 255))
    rule = glyphs.Glyph(font=492, character="`", text=None, file="X Text Icon.png", alt="X", seen="s",
                        trim=True, scale=3)
    out = glyphs.shaped(cell, rule)
    assert out.size == (6, 6)
    # Each pixel a 3 by 3 block, with no blend at the edge between two colours.
    assert {out.getpixel((x, y)) for x in range(3) for y in range(3)} == {(255, 0, 0, 255)}
    assert {out.getpixel((x, y)) for x in range(3, 6) for y in range(3, 6)} == {(0, 0, 255, 255)}


def test_a_scale_that_is_not_a_whole_number_is_refused() -> None:
    with pytest.raises(ValueError, match="scale"):
        glyphs._glyph({"font": 492, "character": "`", "file": "X.png", "alt": "X", "seen": "s", "scale": 1.5})


def test_an_icon_file_is_looked_up_by_font_and_character() -> None:
    icon = next(one for one in glyphs.rules().glyphs if one.file is not None)
    assert glyphs.icon_file(icon.font, icon.character) == icon.file
    with pytest.raises(KeyError):
        glyphs.icon_file(icon.font + 100000, icon.character)
    assert glyphs.icon_file(icon.font, None) is None
