"""The star chart and the constellations: drawn where the game draws them."""

from __future__ import annotations

import io
import json
from collections.abc import Callable
from pathlib import Path
from typing import Any

import pytest
from PIL import Image

from idleonwikibot.core.extract.source import GameNotFound, load_bundle
from idleonwikibot.core.wiki import star_charts
from idleonwikibot.core.wiki.files import ImageIndex
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects import star_signs
from idleonwikibot.repos.version import Version

RED, GREEN, BLUE, GREY = (255, 0, 0, 255), (0, 255, 0, 255), (0, 0, 255, 255), (128, 128, 128, 255)
CHRONUS = star_charts.CHARTS[0]


@pytest.fixture
def images(tmp_path: Path) -> ImageIndex:
    """A tiny export: a grey chart, a red title, green and blue icons, a frame sheet."""
    pictures = {
        CHRONUS.background: Image.new("RGBA", star_charts.PICTURE, GREY),
        CHRONUS.title: Image.new("RGBA", (5, 5), RED),
        "assets/data/SignStar2a.png": Image.new("RGBA", star_charts.ICON, GREEN),
        "assets/data/SignStarA2.png": Image.new("RGBA", CHRONUS.cosmos_size, BLUE),
    }
    sheet = Image.new("RGBA", (432, 396))
    sheet.paste(RED, (36, 0, 72, 36))  # frame 1: the first constellation, done
    pictures[star_charts.FRAMES] = sheet
    written = {}
    for key, picture in pictures.items():
        name = key.rsplit("/", 1)[-1]
        picture.save(tmp_path / name)
        written[key] = name
    (tmp_path / "_index.json").write_text(json.dumps({"written": written}), encoding="utf-8")
    return ImageIndex(tmp_path)


def _pixel(png: bytes, at: tuple[int, int]) -> tuple[int, ...]:
    return tuple(Image.open(io.BytesIO(png)).convert("RGBA").getpixel(at))  # type: ignore[arg-type]


def test_a_sign_is_drawn_where_the_screen_attaches_its_icon(images: ImageIndex) -> None:
    # The screen attaches the background at (6, 37), so a sign at (48, 82)
    # sits at (42, 45) on the picture.
    signs = [star_charts.Sign(0, 48, 82), star_charts.Sign(21, 100, 100)]
    png = star_charts.chart_picture(CHRONUS, signs, images).png
    assert _pixel(png, (42, 45)) == GREEN
    assert _pixel(png, (41, 45)) == GREY
    # Row 21 of the first chart is its cosmos, drawn with the larger icon.
    assert _pixel(png, (94, 63)) == BLUE
    assert _pixel(png, (10, 304)) == RED


def test_a_sign_of_another_chart_is_left_off(images: ImageIndex) -> None:
    png = star_charts.chart_picture(CHRONUS, [star_charts.Sign(40, 48, 82)], images).png
    assert _pixel(png, (42, 45)) == GREY


def test_the_background_is_the_chart_before_its_signs(images: ImageIndex) -> None:
    drawn = star_charts.background(CHRONUS, images)
    assert drawn.name == "Chronus Star Chart Background.png"
    assert Image.open(io.BytesIO(drawn.png)).size == star_charts.PICTURE
    assert _pixel(drawn.png, (10, 304)) == RED


def test_a_constellation_is_its_done_frame(images: ImageIndex) -> None:
    (one,) = star_charts.frames([star_charts.Constellation(0, "A-1", 50, 50)], images)
    assert one.name == "Constellation A-1.png"
    assert set(Image.open(io.BytesIO(one.png)).get_flattened_data()) == {RED}


def test_the_same_build_gives_the_same_bytes(images: ImageIndex) -> None:
    signs = [star_charts.Sign(0, 48, 82, "1a")]
    assert (star_charts.chart_picture(CHRONUS, signs, images).png
            == star_charts.chart_picture(CHRONUS, signs, images).png)


def test_the_placements_are_the_ones_the_game_draws_at() -> None:
    try:
        code = load_bundle(None, None).data.decode("utf-8")
    except GameNotFound:
        pytest.skip("the game is not installed")
    x, y = star_charts.BACKGROUND_AT
    tx, ty = star_charts.TITLE_AT
    assert f"c.attachImageToActor(this._UIinventory8[0],this.actor,{x},{y},1)" in code
    assert f"c.attachImageToActor(this._UIinventory8[3],this.actor,{tx},{ty},1)" in code
    assert 'k._customBlock_addImgInst("SignBG"+Math.round(c.asNumber(this._GenINFO[75])+1)+".png")' in code
    # The tabs' sizes, and the rows drawn with the cosmos icons.
    assert "0==this._GenINFO[75]?this._DummyNumber2=34:(1==this._GenINFO[75]||2==this._GenINFO[75])" \
        "&&(this._DummyNumber2=30)" in code
    for chart in star_charts.CHARTS:
        condition = f"{chart.cosmos}==t&&0==this._GenINFO[0]&&{chart.tab - 1}==this._GenINFO[75]"
        assert condition + "?this._UIinventory8[1][t]" in code or condition + "&&(this._UIinventory8[1][t]" in code
        assert f'k._customBlock_addImgInst("SignStar{chart.letter.upper()}2.png")' in code
    # A constellation is created at (x - 8, y - 40) showing frame 2i or 2i + 1.
    assert "setCurrentFrame(2*i+1):c.getLastCreatedActor().setCurrentFrame(2*i)" in code


def test_star_signs_carry_their_place_on_the_chart(extracted: Callable[[str], Version]) -> None:
    page: dict[str, Any] = json.loads(
        star_signs.star_signs_data(Source.for_version(extracted("1.22")), "1.22").text
    )
    buff = page["signs"][0]
    assert (buff["name"], buff["row"], buff["x"], buff["y"]) == ("The Buff Guy", 0, 42, 45)
    assert all("row" in one for one in page["signs"])
    cosmos = {one["row"]: one["name"] for one in page["signs"]}
    assert [cosmos[chart["cosmos"]] for chart in page["charts"]] == [
        "Chronus Cosmos", "Hydron Cosmos", "Seraph Cosmos",
    ]
    assert page["charts"][1]["icon"] == "SignStar2b.png"
    # Hydron's and Seraph's cosmos icons are larger than Chronus'.
    assert [(one["cosmosWidth"], one["cosmosHeight"]) for one in page["charts"]] == [
        (38, 34), (46, 42), (46, 42),
    ]
