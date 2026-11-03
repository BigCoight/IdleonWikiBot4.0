"""The new-art plan: each kind's rule on a small fixture, and the hand-kept file against the newest build."""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path

from idleonwikibot.core.wiki import new_art
from idleonwikibot.core.wiki.files import ImageIndex
from idleonwikibot.core.wiki.picture_index import PictureIndex, Rule
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.wiki_file_list import WikiFiles
from idleonwikibot.models.overrides.wiki.row_pictures import (
    ArtPart,
    NewArt,
    RowPicturesFile,
)
from idleonwikibot.models.plumbing.assets.asset import Asset, split_family
from idleonwikibot.models.plumbing.assets.asset_kind import AssetKind, NamedBy
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.plumbing.assets.asset_repo import AssetRepo


def asset(name: str, display: str | None = None, by: NamedBy = NamedBy.Unnamed) -> Asset:
    family, index = split_family(name)
    return Asset(path=f"assets/data/{name}.png", name=name, kind=AssetKind.Image, size=1, preload=True,
                 display_name=display, named_by=by, family=family, index=index)


ASSETS = [asset("Ribbon0"), asset("Ribbon1"), asset("Ribbon2"), asset("Card0", "Ghost Card"),
          asset("Card1", "Frog Card"), asset("Card2", "Toad Card"), asset("Shop0"), asset("Shop9"),
          asset("Hat", "Witch Hat", NamedBy.Item), asset("NametagLeft_3"), asset("ban_k"), asset("Vine0"),
          asset("Blob0"), asset("Blob1")]
GAME = {one.path: f"sha-{one.name}" for one in ASSETS}
WIKI = WikiFiles({"sha-Ribbon0": ("Ribbon1.png",), "sha-Ribbon1": ("Ribbon2.png",),
                  "sha-Card0": ("Ghost Card.png",), "sha-Card1": ("Frog Card.png",),
                  "sha-Shop0": ("Gold Ball Shop 1.png",), "sha-Blob0": ("Pink Blob.png",)})
KEPT = NewArt(part=[ArtPart(pattern=r"Nametag(Left|Middle|Right)_\d+", why="a nametag piece")],
              hand=[ArtPart(pattern="ban_[a-z]", why="a pack banner")])


def plan(new: list[str], index: PictureIndex | None = None) -> dict[str, new_art.Judged]:
    found = new_art.judge([f"assets/data/{one}.png" for one in new], {one.path: one for one in ASSETS}, GAME,
                          WIKI, index or PictureIndex({}), {"Arcade": Rule("Arcade", asset="Shop{#i}")}, KEPT)
    return {one.asset.rsplit("/", 1)[-1].removesuffix(".png"): one for one in found.judged}


def test_a_family_the_wiki_numbers_from_one_is_named_from_one() -> None:
    assert plan(["Ribbon2"])["Ribbon2"].name == "Ribbon3.png"


def test_a_family_named_by_display_name_and_an_item_by_its_name() -> None:
    judged = plan(["Card2", "Hat"])
    assert judged["Card2"].name == "Toad Card.png"
    assert judged["Hat"].name == "Witch Hat.png"


def test_a_row_rule_names_its_sprite_and_a_sprite_no_row_reaches_waits() -> None:
    index = PictureIndex({"Arcade": {"Bonus 9": {"want": "Gold Ball Shop 10.png", "sprite": "assets/data/Shop9.png"}}})
    assert plan(["Shop9"], index)["Shop9"].name == "Gold Ball Shop 10.png"
    waiting = plan(["Shop9"])["Shop9"]
    assert not waiting.name and "no Arcade row draws it yet" in waiting.why


def test_what_no_rule_names_is_held_back_with_its_reason() -> None:
    judged = plan(["NametagLeft_3", "ban_k", "Vine0", "Blob1", "Ribbon0"])
    assert judged["NametagLeft_3"].why == "a nametag piece"
    assert "a pack banner" in judged["ban_k"].why
    assert "holds none of its family" in judged["Vine0"].why
    assert "no rule names it" in judged["Blob1"].why
    # Bytes the wiki already holds are no new picture to send.
    assert "Ribbon0" not in judged
    assert not any(one.name for one in judged.values())


def test_the_hand_kept_file_names_only_assets_of_the_newest_build(newest: Callable[[], Version]) -> None:
    assets = Source.for_version(newest()).repo(AssetRepo)
    found = new_art.judge([], dict(assets.items()), {}, WikiFiles({}), PictureIndex({}), {},
                          override_file(RowPicturesFile).new_art)
    assert found.problems == []


def test_a_new_sheet_brings_its_animations_and_a_companion_only_its_idle_one(tmp_path: Path) -> None:
    images = tmp_path / "1.25" / "images"
    for folder, name in (("Enemies/Sprites/Companion", "Cat"), ("Enemies/Sprites/Rift", "Frog")):
        (images / folder).mkdir(parents=True)
        for one in (f"{name}.png", f"{name} Idle.gif", f"{name} Walking.gif"):
            (images / folder / one).write_bytes(b"x")
    written: dict[str, dict[str, str]] = {"written": {
        "assets/graphics/1x/sprite-2-1.png": "Enemies/Sprites/Companion/Cat.png",
        "assets/graphics/1x/sprite-2-2.png": "Enemies/Sprites/Rift/Frog.png"}}
    arrived: dict[str, list[dict[str, str]]] = {
        "art": [{"key": f"sprite-2-{n}.png", "id": f"assets/graphics/1x/sprite-2-{n}.png", "picture": "x"} for n in (1, 2)],
        "sheets": [{"key": "sprite-2-1.png"}, {"key": "sprite-2-2.png"}]}
    (images / "_index.json").write_text(json.dumps(written), encoding="utf-8")
    (tmp_path / "1.25" / "new").mkdir()
    (tmp_path / "1.25" / "new" / "new.json").write_text(json.dumps(arrived), encoding="utf-8")
    found = new_art.animations("1.25", tmp_path, ImageIndex(images))
    assert sorted(path.name for _source, path in found) == ["Cat Idle.gif", "Frog Idle.gif", "Frog Walking.gif"]
