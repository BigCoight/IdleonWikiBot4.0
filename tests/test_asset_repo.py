"""Naming packaged assets from the game data."""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path
from typing import Any

import pytest

from idleonwikibot.core.extract.errors import StaleSection
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.models.plumbing.assets.asset import Asset
from idleonwikibot.models.plumbing.assets.asset_kind import NamedBy
from idleonwikibot.models.plumbing.assets.asset_records import ResourceRecord
from idleonwikibot.repos._core.overrides import FamilyBinding
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.plumbing.assets.asset_repo import AssetRepo, resource_records


@pytest.fixture(scope="module")
def assets(cut: Callable[..., Version]) -> AssetRepo:
    """The newest capture's assets, or a skip where its table predates the shape.

    Skipped rather than failed. A capture is brought current one command at a
    time and on demand, so an archive whose newest capture is older than the
    reader is a state to pass through, not a fault in the code under test -- and
    a failure here would say the naming is broken when it is the corpus that is
    old.
    """
    try:
        repo = AssetRepo.load(cut())
    except StaleSection as stale:
        pytest.skip(str(stale))
    assert isinstance(repo, AssetRepo)
    return repo


@pytest.fixture(scope="module")
def resources(
    assets: AssetRepo, cut: Callable[..., Version]
) -> list[ResourceRecord]:
    """The same capture's resource table, once `assets` has shown it can answer."""
    return resource_records(cut())


def _capture_holding(root: Path, records: list[dict[str, Any]]) -> Version:
    """A capture whose resource table is exactly these records."""
    (root / "older").mkdir()
    (root / "older" / "_resources.json").write_text(
        json.dumps(records), encoding="utf-8"
    )
    return Version("older", sections_root=root, strict=False)


def by_name(repo: AssetRepo, name: str) -> Asset:
    for asset in repo.as_list:
        if asset.name == name:
            return asset
    raise AssertionError(f"No asset named {name}")


class TestWhichPictureASpriteFileIs:
    """The sheet route, which is the one that can be wrong without looking it.

    Every failure here produces a real monster's name on another monster's
    picture: nothing raises, no count moves, and only the picture says so.
    """

    def test_a_sheet_is_named_before_the_sprite_it_belongs_to(
        self, assets: AssetRepo
    ) -> None:
        # The actor type has one name for all 238 of sprite 2's files. Asking it
        # first buries every monster underneath `Monster` and the sprite export,
        # which cuts what `namedBy: Sprite` marks, then finds nothing to cut.
        sheets = [
            asset
            for asset in assets.as_list
            if asset.name.startswith("sprite-2-") and asset.named_by is NamedBy.Sprite
        ]
        assert len(sheets) > 200
        assert all(asset.display_name != "Monster" for asset in sheets)

    def test_a_sheet_takes_the_animation_whose_id_it_carries(
        self, assets: AssetRepo
    ) -> None:
        # These two are the pair that proves counting from the record's order is
        # not the same rule: `w7b2` is listed before `w7b12` and is drawn on the
        # later file. 214 is a pirate captain in a skull hat and 215 is a spiky
        # mine, so an ordinal has each under the other's name.
        assert by_name(assets, "sprite-2-214").display_name == "Dreadnaught Captain"
        assert by_name(assets, "sprite-2-215").display_name == "Boomy Mine"

    def test_armadillo_is_on_its_own_sheet(self, assets: AssetRepo) -> None:
        # The pair that first showed a counted list slipping: `sprite-2-239` is
        # the Gold Champion Troll and was filed, animated and shipped as
        # Armadillo, whose own sheet is seven along. Both were pinned by hand
        # for two years; the id puts them there on its own.
        assert by_name(assets, "sprite-2-239").display_name == "Gold Champion Troll"
        assert by_name(assets, "sprite-2-246").display_name == "Armadillo"

    def test_a_file_no_animation_claims_is_not_named_after_its_neighbour(
        self, assets: AssetRepo
    ) -> None:
        # Spare art: sprite 2 ships 238 files and declares 233 animations. An
        # ordinal closes over the gap and moves every later name along by one.
        for stem in ("sprite-2-180", "sprite-2-188", "sprite-2-208"):
            assert by_name(assets, stem).named_by is not NamedBy.Sprite

    def test_the_sprites_own_name_answers_where_no_sheet_can(
        self, assets: AssetRepo
    ) -> None:
        # The actor type is still the answer for a file whose animation is not a
        # monster -- it is the game's own word for what the sprite is, and it is
        # asked second rather than not at all.
        asset = by_name(assets, "sprite-359-0")
        assert asset.named_by is NamedBy.Resource
        assert asset.display_name == "Scenery2"


class TestWhatTheSectionHasToCarry:
    """The two fields the sheet route depends on, and the older shape beside them.

    Fifty capture directories were written before either field existed, so both
    the reading and the fallback are live and neither can be assumed.
    """

    def test_a_row_says_what_kind_of_thing_it_is(
        self, resources: list[ResourceRecord]
    ) -> None:
        assert all(row.type for row in resources)
        assert {row.type for row in resources} > {"MbsSprite", "MbsMusic"}

    def test_every_animation_carries_the_id_that_is_its_filename(
        self, resources: list[ResourceRecord]
    ) -> None:
        # Without it no sheet is named at all, so a section that lost the field
        # would empty the sixth naming route while everything still passed.
        animations = [
            one for row in resources for one in row.animations
        ]
        assert len(animations) > 800
        assert all(one.id is not None for one in animations)

    def test_a_section_written_before_the_type_refuses_rather_than_answering(
        self, tmp_path: Path
    ) -> None:
        # The typecode beside a row is a position in that build's own type list,
        # so reading the older shape by it puts a record's id back as its name --
        # `f` where the answer is `Scenery2`, on a row that looks ordinary. What
        # makes it worth refusing is that nothing else says so: no count moves.
        version = _capture_holding(
            tmp_path, [{"id": 359, "kind": 16, "name": "Scenery2"}]
        )
        with pytest.raises(StaleSection) as raised:
            resource_records(version)
        assert "a record stated its type" in str(raised.value)
        assert "extract --version older" in str(raised.value)

    def test_a_section_written_before_the_animation_id_refuses_too(
        self, tmp_path: Path
    ) -> None:
        # Counting the animations instead is the same wrong answer reached
        # politely: it had 75 of 534 sheets under another monster's name.
        version = _capture_holding(
            tmp_path,
            [
                {
                    "id": 2,
                    "kind": 3,
                    "type": "MbsSprite",
                    "name": "monsters",
                    "animations": [{"name": "w7b2", "durations": [1, 1]}],
                }
            ],
        )
        with pytest.raises(StaleSection) as raised:
            resource_records(version)
        assert "an animation stated its id" in str(raised.value)

    def test_a_current_section_is_handed_back_whole(self, tmp_path: Path) -> None:
        # The gate reads the two fields and nothing else: a table carrying them
        # is passed through untouched, so no row is dropped on the way in.
        records: list[dict[str, Json]] = [
            {"id": 363, "kind": 1, "type": "MbsMusic", "name": "GrassMaps"},
            {
                "id": 2,
                "kind": 3,
                "type": "MbsSprite",
                "name": "monsters",
                "animations": [{"id": 215, "name": "w7b2", "durations": [1, 1]}],
            },
        ]
        assert resource_records(_capture_holding(tmp_path, records)) == [ResourceRecord.from_entry(one) for one in records]


def test_a_sound_takes_the_name_the_table_declares(assets: AssetRepo) -> None:
    # The old reader answered `k` here, which is the record's own id read back
    # as a name: printable, plausible, and not a name.
    asset = by_name(assets, "sound-363")
    assert asset.named_by is NamedBy.Resource
    assert asset.display_name == "GrassMaps"


def test_the_actor_type_names_its_sprites_files(assets: AssetRepo) -> None:
    # Actor type 1 is `Monster` and its name was blank under the old reader, so
    # nothing named the sprite as a whole and the five files with no animation
    # were unnamed rather than honestly generic.
    asset = by_name(assets, "sprite-2-180")
    assert asset.named_by is NamedBy.Resource
    assert asset.display_name == "Monster"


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
    # ConTower is bound to ConstructionBuildingRepo in overrides/names/asset_families.toml.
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
    # three upgrades `UNDER CONSTRUCTION`, which the placeholder guard refuses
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
    from idleonwikibot.repos.plumbing.assets.asset_naming import _row_name

    class Row:
        name = "Quick Ref Access"

        class Meta:
            match_on = "name"

        def render(self) -> str:  # pragma: no cover - must not be reached
            return "name=Quick Ref Access; cost=500; bonus=..."

    class Fake:
        as_list = [Row()]

    binding = FamilyBinding("NjJupg", "JadeEmporiumUpgradeRepo", 0, "code")
    assert _row_name(Fake(), 0, binding) == "Quick Ref Access"  # type: ignore[arg-type]
    assert _row_name(Fake(), 7, binding) is None  # type: ignore[arg-type]


def test_a_display_name_that_is_the_id_spelled_back_is_not_a_name(
    assets: AssetRepo,
) -> None:
    # `CardsA0`'s row in the item table is called `CardsA0`. Taking it left the
    # picture named after itself and stopped the card families ever being asked
    # -- the id spelled back is not a name.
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
