"""Naming packaged assets from the game data."""

from __future__ import annotations

import pytest

from idleonwikibot.models.enums.asset_kind import NamedBy
from idleonwikibot.models.misc.asset import Asset
from idleonwikibot.repos.misc.asset_repo import AssetRepo
from idleonwikibot.repos.overrides import FamilyBinding
from idleonwikibot.repos.version import Version


@pytest.fixture(scope="module")
def assets(newest_capture_label: str) -> AssetRepo:
    repo = AssetRepo.load(Version(newest_capture_label, strict=False))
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
    assert by_name(assets, "NjJupg46").display_name == "Optimal Optometry"
    assert by_name(assets, "NjJupg50").display_name is None
    # 47 to 49 are inside the table and still unnamed: the game calls those
    # three upgrades `UNDER CONSTRUCTION`, which decision 129's guard refuses
    # the same way it refuses `DONTFILL`. That is a different thing from
    # running off the end of the table, and the catalogue says so by leaving
    # both `None` -- the distinction lives in `reports/unnamed-images.md`.
    assert by_name(assets, "NjJupg47").display_name is None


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


def test_a_display_name_that_is_the_id_spelled_back_is_not_a_name(
    assets: AssetRepo,
) -> None:
    # `CardsA0`'s row in the item table is called `CardsA0`. Taking it left the
    # picture named after itself and stopped the card families ever being asked
    # -- decision 22 in the one place it had not reached (decision 129).
    asset = by_name(assets, "CardsA0")
    assert asset.named_by is NamedBy.Family
    assert asset.display_name == "Green Mushroom Card"


def test_the_games_own_placeholder_is_not_a_name(assets: AssetRepo) -> None:
    # 278 item slots are called `DONTFILL`, which says the slot is unused, not
    # that the picture is of a thing called DONTFILL. Kept, it named 278
    # pictures the same and cost 278 disambiguating suffixes.
    named = [a for a in assets.as_list if a.display_name == "DONTFILL"]
    assert named == []


def test_a_card_reaches_its_monsters_name_through_the_card_table(
    assets: AssetRepo,
) -> None:
    # The multi-hop the brief asked for, and it was already built: the family
    # binding reaches `CardRepo["A0"]`, whose display name `CardRepo` had
    # already resolved from `MonsterRepo`. Both card families use it.
    for name in ("CardsA0", "2CardsA0"):
        asset = by_name(assets, name)
        assert asset.named_by is NamedBy.Family
        assert asset.display_name == "Green Mushroom Card"
