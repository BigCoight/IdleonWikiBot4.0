"""The Sailing map: drawn where the game draws, and the same every time."""

from __future__ import annotations

import io
import json
from pathlib import Path

import pytest
from PIL import Image

from idleonwikibot.core.extract.source import GameNotFound, load_bundle
from idleonwikibot.core.wiki import sailing_map
from idleonwikibot.core.wiki.files import ImageIndex
from idleonwikibot.models.world_5.sailing.sailing_island import SailingIsland

RED, GREEN, BLUE, WHITE = (255, 0, 0, 255), (0, 255, 0, 255), (0, 0, 255, 255), (255,) * 4


@pytest.fixture
def images(tmp_path: Path) -> ImageIndex:
    """A tiny export: a grey background, solid sprites, 3x5 white digits."""
    pictures = {
        sailing_map.BACKGROUND: Image.new("RGBA", (944, 460), (128, 128, 128, 255)),
        "assets/data/SailingNewIsle0.png": Image.new("RGBA", (10, 10), RED),
        "assets/data/SailingNewIsle1.png": Image.new("RGBA", (10, 10), GREEN),
        sailing_map.DOCK: Image.new("RGBA", (4, 4), BLUE),
    }
    for n in range(10):
        pictures[sailing_map.DIGIT.format(n)] = Image.new("RGBA", (3, 5), WHITE)
    written = {}
    for key, picture in pictures.items():
        name = key.rsplit("/", 1)[-1]
        picture.save(tmp_path / name)
        written[key] = name
    (tmp_path / "_index.json").write_text(json.dumps({"written": written}), encoding="utf-8")
    return ImageIndex(tmp_path)


def _island(name: str, centre: tuple[int, int], dock: tuple[int, int]) -> SailingIsland:
    row = ["Sahara", "25", "0", "-1", "-1", "10", "1.2", "0,0", "2"]
    return SailingIsland.from_row(
        row, name=name, map_x=centre[0], map_y=centre[1], dock_x=dock[0], dock_y=dock[1]
    )


def _islands(count: int = 17) -> list[SailingIsland]:
    return [_island(f"I{n}", (100 + 40 * (n % 20), 100 + 10 * n), (60, 60)) for n in range(count)]


def _pixel(png: bytes, at: tuple[int, int]) -> tuple[int, ...]:
    return tuple(Image.open(io.BytesIO(png)).convert("RGBA").getpixel(at))  # type: ignore[arg-type]


def test_the_same_build_gives_the_same_bytes(images: ImageIndex) -> None:
    first = sailing_map.compose(_islands(), images).png
    assert sailing_map.compose(_islands(), images).png == first


def test_the_picture_is_the_backgrounds_size(images: ImageIndex) -> None:
    drawn = Image.open(io.BytesIO(sailing_map.compose(_islands(), images).png))
    assert drawn.size == (944, 460)


def test_screen_coordinates_are_moved_by_the_backgrounds_offset(images: ImageIndex) -> None:
    # The screen attaches Map_ui at (9, 8), so a sprite it attaches at (648,
    # 380) sits at (639, 372) on the picture. Drawing at the raw point shifts
    # every island by nine pixels and nothing looks wrong.
    png = sailing_map.compose(_islands(), images).png
    assert _pixel(png, (639, 372)) == RED
    assert _pixel(png, (638, 372)) != RED
    assert _pixel(png, (808, 153)) == GREEN


def test_a_dock_is_drawn_at_the_routes_end_less_its_offset(images: ImageIndex) -> None:
    png = sailing_map.compose(_islands(), images).png
    # Route end (60, 60), offset (-20, -15), background offset (-9, -8).
    assert _pixel(png, (31, 37)) == BLUE
    assert _pixel(png, (30, 37)) != BLUE


def test_the_number_is_centred_on_the_islands_centre(images: ImageIndex) -> None:
    islands = [_island("One", (300, 200), (60, 60))]
    png = sailing_map.compose(islands, images).png
    # "1" is 3x5; centred on (291, 192) it covers x 290-292, y 190-194.
    assert _pixel(png, (290, 190)) == WHITE and _pixel(png, (292, 194)) == WHITE
    assert _pixel(png, (289, 190)) != WHITE and _pixel(png, (293, 190)) != WHITE


def test_the_newest_islands_are_drawn_only_when_the_game_has_them(images: ImageIndex) -> None:
    png = sailing_map.compose(_islands(15), images).png
    assert _pixel(png, (639, 372)) != RED


def test_an_island_with_no_centre_is_refused(images: ImageIndex) -> None:
    # A number at a guessed place is a wrong map that looks right.
    row = ["Sahara", "25", "0", "-1", "-1", "10", "1.2", "0,0", "2"]
    lost = SailingIsland.from_row(row, name="Lost")
    with pytest.raises(sailing_map.MissingPlacement, match="Lost"):
        sailing_map.compose([lost], images)


def test_the_manifest_names_the_file_and_its_source(images: ImageIndex, tmp_path: Path) -> None:
    drawn = sailing_map.compose(_islands(), images)
    manifest = sailing_map.write(drawn, tmp_path / "out", "1.22")
    entry = json.loads(manifest.read_text(encoding="utf-8"))
    assert entry["name"] == "Sailing Map.png"
    assert (manifest.parent / entry["file"]).read_bytes() == drawn.png
    assert "<code>Map_ui.png</code>" in entry["text"] and "1.22" in entry["text"]


@pytest.mark.slow
def test_the_placements_are_the_ones_the_game_draws_at() -> None:
    # The placements exist only in the Sailing screen's code. A patch that
    # moves one fails here instead of publishing an island in the old place.
    try:
        code = load_bundle(None, None).data.decode("utf-8")
    except GameNotFound:
        pytest.skip("the game is not installed")
    assert "c.attachImageToActor(this._UIinventory13[0],this.actor,9,8,1)" in code
    for index, sprite, (x, y) in sailing_map.NEW_ISLANDS:
        name = sprite.rsplit("/", 1)[-1]
        slot = 3 + int(name[-5])
        assert f'this._UIinventory13[36][{slot}]=k._customBlock_addImgInst("{name}")' in code
        assert (
            f'-1==a.engine.getGameAttribute("Sailing")[0][{index}]&&(c.attachImageToActor('
            f"this._UIinventory13[36][{slot}],this.actor,{x},{y},1)"
        ) in code
    dx, dy = sailing_map.DOCK_OFFSET
    assert f"Math.round({dx}+c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h" \
        ".SailingMapPaths[t][0|this._DN1][0]))" in code
    assert f"Math.round({dy}+c.asNumber(a.engine.getGameAttribute(\"CustomLists\").h" \
        ".SailingMapPaths[t][0|this._DN1][1]))" in code
