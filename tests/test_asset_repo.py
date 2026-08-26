"""Naming packaged assets from the game data."""

from __future__ import annotations

import pytest

from idleonwikibot.models.enums.asset_kind import NamedBy
from idleonwikibot.models.misc.asset import Asset
from idleonwikibot.repos.misc.asset_repo import AssetRepo
from idleonwikibot.repos.overrides import FamilyBinding
from idleonwikibot.repos.version import Version

VERSION = "1.19"


@pytest.fixture(scope="module")
def assets() -> AssetRepo:
    repo = AssetRepo.load(Version(VERSION, strict=False))
    assert isinstance(repo, AssetRepo)
    return repo


def by_name(repo: AssetRepo, name: str) -> Asset:
    for asset in repo.as_list:
        if asset.name == name:
            return asset
    raise AssertionError(f"No asset named {name}")


def test_every_manifest_entry_is_listed(assets: AssetRepo) -> None:
    # A catalogue that quietly drops the assets it cannot name is worse than no
    # catalogue: it looks complete.
    assert len(assets.as_list) > 17_000
    assert all(a.path.startswith("assets/") for a in assets.as_list)


def test_item_icons_take_the_item_display_name(assets: AssetRepo) -> None:
    asset = by_name(assets, "EquipmentHats1")
    assert asset.named_by is NamedBy.Item
    assert asset.display_name
    assert asset.display_name != asset.name


def test_family_members_take_the_row_name(assets: AssetRepo) -> None:
    # ConTower is bound to BuildingRepo in overrides/asset_families.toml.
    asset = by_name(assets, "ConTower0")
    assert asset.named_by is NamedBy.Family
    assert asset.family == "ConTower"
    assert asset.index == 0
    assert asset.display_name == "3D Printer"


def test_both_files_of_a_scene_take_the_map_name(assets: AssetRepo) -> None:
    # A map ships as a .mbs and a .scn under one number, and the scene table
    # names the number rather than the file, so both must land on it.
    for path in ("assets/data/scene-15.mbs", "assets/data/scene-15.scn"):
        asset = assets.get(path)
        assert asset is not None
        assert asset.named_by is NamedBy.Scene
        assert asset.display_name == "SewerB"


def test_the_scene_table_is_preferred_to_a_family_binding(assets: AssetRepo) -> None:
    # `scene-15` also splits into the family `scene-` at index 15. The game's own
    # table settles it; a hand-written binding on that prefix must not shadow it.
    asset = assets.get("assets/data/scene-15.mbs")
    assert asset is not None
    assert asset.family == "scene-"
    assert asset.index == 15
    assert asset.named_by is NamedBy.Scene


def test_unnamed_assets_say_so_rather_than_inventing_a_name(
    assets: AssetRepo,
) -> None:
    unnamed = [a for a in assets.as_list if a.named_by is NamedBy.Unnamed]
    assert unnamed, "expected some assets to still be unidentified"
    assert all(a.display_name is None for a in unnamed)


def test_spare_artwork_past_the_end_of_a_table_stays_unnamed(
    assets: AssetRepo,
) -> None:
    # JadeUpg has 50 rows but the game ships 51 icons.
    assert by_name(assets, "NjJupg49").display_name
    assert by_name(assets, "NjJupg50").display_name is None


def test_names_that_are_not_prefix_plus_number_have_no_family(
    assets: AssetRepo,
) -> None:
    asset = by_name(assets, "AlienTree")
    assert asset.family is None
    assert asset.index is None


def test_row_name_prefers_the_field_the_model_keys_itself_on() -> None:
    from idleonwikibot.repos.misc.asset_repo import _row_name

    class Row:
        name = "Quick Ref Access"

        class Meta:
            match_on = "name"

        def render(self) -> str:  # pragma: no cover - must not be reached
            return "name=Quick Ref Access; cost=500; bonus=..."

    class Fake:
        as_list = [Row()]

    binding = FamilyBinding("NjJupg", "JadeUpgradeRepo", 0, "code")
    assert _row_name(Fake(), 0, binding) == "Quick Ref Access"  # type: ignore[arg-type]
    assert _row_name(Fake(), 7, binding) is None  # type: ignore[arg-type]
