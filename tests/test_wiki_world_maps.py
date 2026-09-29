"""The world maps: the game's pictures, its glyphs, and where it draws a node."""

from __future__ import annotations

import gzip
import io
import json
import re
from pathlib import Path

import pytest
from PIL import Image

from idleonwikibot.core.extract.manifest import read_manifest
from idleonwikibot.core.extract.pak import PakError, load_pak
from idleonwikibot.core.extract.source import GameNotFound, load_bundle
from idleonwikibot.core.wiki import world_maps
from idleonwikibot.core.wiki.files import ImageIndex

RED, GREEN, BLUE = (255, 0, 0, 255), (0, 255, 0, 255), (0, 0, 255, 255)


@pytest.fixture
def images(tmp_path: Path) -> ImageIndex:
    """A tiny export: grey backgrounds, a red Rift island, a font of two colours."""
    pictures = {world_maps.BACKGROUND.format(n): Image.new("RGBA", (811, 433), (128, 128, 128, 255))
                for n in world_maps.FILES}
    pictures["assets/data/UIMap4b.png"] = Image.new("RGBA", (10, 10), RED)
    font = Image.new("RGBA", (600, 1024))
    font.paste(GREEN, (3, 94, 26, 112))
    font.paste(BLUE, (185, 4, 214, 28))
    pictures[world_maps.FONT] = font
    written = {}
    for key, picture in pictures.items():
        name = key.rsplit("/", 1)[-1]
        picture.save(tmp_path / name)
        written[key] = name
    (tmp_path / "_index.json").write_text(json.dumps({"written": written}), encoding="utf-8")
    return ImageIndex(tmp_path)


def _pixel(png: bytes, at: tuple[int, int]) -> tuple[int, ...]:
    return tuple(Image.open(io.BytesIO(png)).convert("RGBA").getpixel(at))  # type: ignore[arg-type]


def test_a_world_with_nothing_added_is_the_games_own_file(images: ImageIndex) -> None:
    drawn = {one.name: one for one in world_maps.worlds(images)}
    first = drawn["Blunder Hills World Map.png"]
    assert first.png == (images.root / "UImap1.png").read_bytes()
    assert len(drawn) == 7


def test_world_4_carries_the_rift_where_the_screen_attaches_it(images: ImageIndex) -> None:
    # Attached at (741, 33) of the screen, whose background sits at (75, 27).
    png = {one.name: one for one in world_maps.worlds(images)}["Hyperion Nebula World Map.png"].png
    assert _pixel(png, (666, 6)) == RED
    assert _pixel(png, (665, 6)) != RED
    assert Image.open(io.BytesIO(png)).size == (811, 433)


def test_the_same_build_gives_the_same_bytes(images: ImageIndex) -> None:
    assert [one.png for one in world_maps.worlds(images)] == [
        one.png for one in world_maps.worlds(images)
    ]
    assert [one.png for one in world_maps.glyphs(images)] == [
        one.png for one in world_maps.glyphs(images)
    ]


def test_the_glyphs_are_cut_from_their_rectangles(images: ImageIndex) -> None:
    area, town = world_maps.glyphs(images)
    assert (area.name, Image.open(io.BytesIO(area.png)).size) == ("World Map Area Node.png", (23, 18))
    assert set(Image.open(io.BytesIO(area.png)).get_flattened_data()) == {GREEN}
    assert (town.name, Image.open(io.BytesIO(town.png)).size) == ("World Map Town Node.png", (29, 24))
    assert set(Image.open(io.BytesIO(town.png)).get_flattened_data()) == {BLUE}


def test_a_node_is_placed_as_the_screen_writes_its_glyph() -> None:
    # Spore Meadows' node is (603, 190): the screen writes `[` at (607, 195),
    # which is (532, 168) on a picture attached at (75, 27).
    assert world_maps.node_at(603, 190, world_maps.AREA) == (532, 168)
    assert world_maps.node_at(562, 167, world_maps.TOWN) == (488, 145)
    assert world_maps.glyph_for(300, 50) is world_maps.TOWN
    assert world_maps.glyph_for(301, 50) is world_maps.AREA


def test_the_manifests_name_each_file(images: ImageIndex, tmp_path: Path) -> None:
    folder = tmp_path / "out"
    manifests = world_maps.write(world_maps.glyphs(images), folder, "1.22")
    entry = json.loads(manifests[0].read_text(encoding="utf-8"))
    assert entry["name"] == entry["file"] == "World Map Area Node.png"
    assert (folder / entry["file"]).is_file()
    assert "1.22" in entry["text"] and "font-106.png" in entry["text"]


def test_the_placements_are_the_ones_the_game_draws_at() -> None:
    # The placements exist only in the world map screen's code. A patch that
    # moves one fails here instead of publishing a node in the old place.
    try:
        code = load_bundle(None, None).data.decode("utf-8")
    except GameNotFound:
        pytest.skip("the game is not installed")
    x, y = world_maps.BACKGROUND_AT
    assert f"c.attachImageToActor(this._UIinventory4[10],this.actor,{x},{y},1)" in code
    assert 'k._customBlock_addImgInst("UImap"+Math.floor(1+c.asNumber(this._GenINFO[19]))+".png")' in code
    layer, (lx, ly) = world_maps.LAYERS[4][0]
    assert f"c.attachImageToActor(this._UIinventory4[41],this.actor,{lx},{ly},1)" in code
    assert f'this._UIinventory4.push(k._customBlock_addImgInst("{layer.rsplit("/", 1)[-1]}"))' in code
    # The draw loop moves the node by (9, 10), then writes each glyph back from it.
    node = 'a.engine.getGameAttribute("CustomLists").h.MapDetails[0|this._DummyRepeatIndex][2]'
    assert f"this._DummyList.push(c.asNumber({node}[0])+9),this._DummyList.push(c.asNumber({node}[1])+10)" in code
    assert (9 - world_maps.AREA.offset[0], 10 - world_maps.AREA.offset[1]) == (5, 5)
    assert (
        'e.drawString("[",Math.round(c.asNumber(this._DummyList[0])-5),'
        "Math.round(c.asNumber(this._DummyList[1])-5))"
    ) in code
    assert (9 - world_maps.TOWN.offset[0], 10 - world_maps.TOWN.offset[1]) == (8, 5)
    assert (
        'e.drawString("₹",Math.round(c.asNumber(this._DummyList[0])-8),'
        "Math.round(c.asNumber(this._DummyList[1])+-5))"
    ) in code
    assert "0==this._DummyRepeatIndex%50?e.drawString(\"₹\"" in code


def test_the_glyphs_are_the_fonts_own_rectangles() -> None:
    try:
        bundle = load_bundle(None, None)
        pak = load_pak()
    except (GameNotFound, PakError):
        pytest.skip("the game is not installed")
    fnt = next(one for one in read_manifest(bundle.data) if one.id == "assets/graphics/1x/font-106.fnt")
    # The pak holds the font's metrics gzipped, as it holds its tables.
    text = gzip.decompress(pak.read(fnt)).decode("utf-8")
    for glyph in (world_maps.AREA, world_maps.TOWN):
        found = re.search(
            rf'<char character="{re.escape(glyph.character)}" id="\d+" x="(\d+)" y="(\d+)" '
            rf'width="(\d+)" height="(\d+)"',
            text,
        )
        assert found is not None, glyph.character
        assert tuple(int(v) for v in found.groups()) == glyph.box
