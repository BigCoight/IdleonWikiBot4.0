"""The map from a game picture to the wiki file holding its bytes."""

from __future__ import annotations

from idleonwikibot.core.wiki import asset_files
from idleonwikibot.core.wiki.asset_files import asset_file, missing, render


def test_a_rendered_map_lists_each_asset_once_by_path() -> None:
    text = render("1.23", {"assets/data/PetUpg1.png": "Egg Capacity Icon.png", "assets/data/A.png": "A.png"})
    assert text.index('"assets/data/A.png"') < text.index('"assets/data/PetUpg1.png"')
    assert "WRITTEN BY CODE" in text and "[files]" in text


def test_the_breeding_icons_and_the_shipments_are_found_by_their_sprite() -> None:
    assert asset_file("assets/data/PetUpg1.png") == "Egg Capacity Icon.png"
    assert asset_file("assets/data/UIboxUpg0.png") == "Fight Shipment.png"
    assert asset_file("assets/data/no such sprite.png") is None


def test_missing_lists_the_assets_no_wiki_file_holds() -> None:
    assert missing(["assets/data/PetUpg1.png", "assets/data/no such sprite.png"]) == ["assets/data/no such sprite.png"]
    assert asset_files.NAME == "asset_files"
