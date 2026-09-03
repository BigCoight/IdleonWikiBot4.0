"""Naming packaged assets from the game data."""

from __future__ import annotations

import pytest

from idleonwikibot.models.enums.asset_kind import NamedBy
from idleonwikibot.models.misc.asset import Asset
from idleonwikibot.repos.misc.asset_repo import AssetRepo, _record_type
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
        self, newest_capture_label: str
    ) -> None:
        section = Version(newest_capture_label, strict=False).section("_resources")
        assert all(row.get("type") for row in section)
        assert {row["type"] for row in section} > {"MbsSprite", "MbsMusic"}

    def test_every_animation_carries_the_id_that_is_its_filename(
        self, newest_capture_label: str
    ) -> None:
        # Without it no sheet is named at all, so a section that lost the field
        # would empty the sixth naming route while everything still passed.
        section = Version(newest_capture_label, strict=False).section("_resources")
        animations = [
            one for row in section for one in (row.get("animations") or [])
        ]
        assert len(animations) > 800
        assert all(one.get("id") is not None for one in animations)

    def test_a_row_written_before_the_type_name_is_read_by_its_typecode(self) -> None:
        # An archived section holds only the typecode. Reading it is what keeps
        # `export --version <an old label>` naming anything at all without a
        # re-extraction first.
        assert _record_type({"kind": 15}) == "MbsMusic"
        assert _record_type({"kind": 16, "type": "MbsActorType"}) == "MbsActorType"
        assert _record_type({"kind": 12}) == ""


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
    # ConTower is bound to BuildingRepo in overrides/names/asset_families.toml.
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
