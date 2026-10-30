"""Grouping asset families into the folder above them.

Two sources with an order between them, and the order is the whole design: an
override wins over the clustering, because the cases worth writing down by hand
are exactly the ones the clustering gets wrong.
"""

from __future__ import annotations

from collections.abc import Iterator
from pathlib import Path

import pytest
from captures import asset_record

from idleonwikibot.core.export import image_groups
from idleonwikibot.core.export.image_groups import group_families, head_word
from idleonwikibot.core.export.images import Category
from idleonwikibot.models.overrides.layout.asset_groups import AssetGroupsFile
from idleonwikibot.repos._core import overrides

#: A one-pixel PNG. The exporter decodes what it writes rather than checking
#: the signature, so this has to carry a real IHDR.
_PNG = bytes.fromhex(
    "89504e470d0a1a0a0000000d49484452"
    "000000010000000108060000001f15c489"
)


@pytest.fixture
def no_overrides(monkeypatch: pytest.MonkeyPatch) -> Iterator[None]:
    """Clustering on its own, independent of the shipped file.

    Without this every test here would break whenever somebody adds a group,
    which is a file they are meant to be able to edit freely.
    """
    monkeypatch.setattr(image_groups, "asset_groups", dict)
    yield


@pytest.fixture
def grouped(monkeypatch: pytest.MonkeyPatch) -> Iterator[None]:
    monkeypatch.setattr(
        image_groups,
        "asset_groups",
        lambda: {"Cards*": "Cards", "2Cards*": "Cards", "CardsBorder": "UI"},
    )
    yield


class TestHeadWord:
    def test_a_leading_run_of_capitals_is_one_word(self) -> None:
        # `UIAnvilArrows` splitting to `U` + `I` + `Anvil` puts it in a folder
        # called `U`, alongside everything else beginning with a capital I.
        assert head_word("UIAnvilArrows") == "UI"

    def test_a_lone_lowercase_letter_joins_the_word_after_it(self) -> None:
        # The game prefixes a whole vocabulary this way -- aBrew, bBar, cFood,
        # dCard. Splitting the letter off collapses all of it into four folders
        # named after single letters.
        assert head_word("aBrewBox") == "aBrew"
        assert head_word("dCardPack") == "dCard"

    def test_a_one_word_family_has_no_group(self) -> None:
        # `Ribbon` is not the leading part of anything, and a folder called
        # `Ribbon` containing only `Ribbon/` is a level of nesting saying nothing.
        assert head_word("Ribbon") is None

    def test_punctuation_and_digits_survive(self) -> None:
        assert head_word("sprite-2-") == "sprite"


class TestClustering:
    def test_families_sharing_a_leading_word_are_grouped(
        self, no_overrides: None
    ) -> None:
        groups = group_families(["aBrewBar", "aBrewBox", "Ribbon"])
        assert groups["aBrewBar"] == "aBrew"
        assert groups["aBrewBox"] == "aBrew"
        assert "Ribbon" not in groups

    def test_one_family_is_not_a_group(self, no_overrides: None) -> None:
        assert group_families(["HoleBellFill", "Ribbon"]) == {}

    def test_a_group_name_of_one_or_two_characters_is_refused(
        self, no_overrides: None
    ) -> None:
        # `2CardsA`..`2CardsZ` cluster under `2`; `UIbar` and `UIboxUpg` under
        # `U`. A folder called `2` is worse than no folder, because it looks
        # like an answer. Twelve of the hundred
        # clusters measured on 1.20a go this way.
        assert group_families(["2CardsA", "2CardsB", "2CardsC"]) == {}
        assert group_families(["UIbar", "UIboxUpg"]) == {}

    def test_a_family_with_no_group_is_absent_not_blank(
        self, no_overrides: None
    ) -> None:
        # A caller joining a path against "" buries everything one level down
        # without failing, which is the quiet kind of wrong this project refuses.
        assert group_families(["Ribbon"]).get("Ribbon") is None


class TestOverrides:
    def test_an_override_reaches_what_clustering_cannot(self, grouped: None) -> None:
        # The reason the file exists. `CardsA` and `2CardsA` are the same kind of
        # picture; nothing in either name says so, and no rule that grouped them
        # would avoid grouping everything else starting with a digit.
        groups = group_families(["CardsA", "2CardsA"])
        assert groups == {"CardsA": "Cards", "2CardsA": "Cards"}

    def test_an_override_beats_the_clustered_answer(self, grouped: None) -> None:
        # Not "fills the gap where clustering had no opinion". The entries worth
        # writing are the ones where the automatic answer is wrong, so deferring
        # to it would ignore the entry precisely when it matters.
        groups = group_families(["CardsBorder", "CardsA", "CardsB"])
        assert groups["CardsBorder"] == "UI"

    def test_the_longest_matching_rule_wins(self, grouped: None) -> None:
        # So a general rule and a specific exception can sit side by side without
        # the answer depending on which was written first.
        assert group_families(["CardsBorder"])["CardsBorder"] == "UI"


class TestTheShippedFile:
    def test_it_parses_and_names_every_group(self) -> None:
        overrides.asset_groups.cache_clear()
        groups = overrides.asset_groups()
        assert groups
        assert all(name and pattern for pattern, name in groups.items())

    def test_two_rules_may_not_claim_one_family(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        # Two rules for one family means the folder a picture lands in depends on
        # file order -- an answer that is right until somebody re-saves the file.
        claimed = AssetGroupsFile.of({"group": [{"name": "Cards", "families": ["Ccards"]}, {"name": "UI", "families": ["Ccards"]}]})

        def read(_model: type[AssetGroupsFile]) -> AssetGroupsFile:
            return claimed

        monkeypatch.setattr(overrides.layout, "override_file", read)
        overrides.asset_groups.cache_clear()
        with pytest.raises(ValueError, match="Two asset groups claim"):
            overrides.asset_groups()
        overrides.asset_groups.cache_clear()


class TestAGroupThatIsAlsoAFamily:
    def test_a_family_may_share_its_directory_with_the_group_it_names(
        self, no_overrides: None
    ) -> None:
        """Eight directories are like this on 1.20a -- `Dung`, `Fish`, `Statue`.

        `Dung` is a family of its own *and* the head word of `DungCredits` and
        53 more, so `Dung/` holds eight pictures beside 54 folders. That is the
        reading a person wants, but it arises from two rules meeting and neither
        of them mentions it, so it is pinned rather than left to luck.
        """
        groups = group_families(["Dung", "DungCredits", "DungEqs"])
        # `Dung` is one word, so it has no group and stays at the top level --
        # which is the same directory the other two are grouped into.
        assert "Dung" not in groups
        assert groups["DungCredits"] == "Dung"
        assert groups["DungEqs"] == "Dung"


class TestTheRepositoryDecidesTheFolder:
    """The repository decides the folder."""

    def test_a_repository_category_beats_the_clustered_group(self) -> None:
        # `Copper.png` is an item's icon whatever its filename clusters with.
        # The clustering is a guess about names; the category is the game's data.
        from idleonwikibot.core.export.images import _folders

        assets = [
            asset_record({"id": "assets/data/CopperA0.png", "kind": "IMAGE"}),
            asset_record({"id": "assets/data/CopperA1.png", "kind": "IMAGE"}),
            asset_record({"id": "assets/data/CopperB0.png", "kind": "IMAGE"}),
            asset_record({"id": "assets/data/CopperB1.png", "kind": "IMAGE"}),
        ]
        categories = {"assets/data/CopperA0.png": Category("Item")}
        folders = _folders(assets, categories)
        assert folders["assets/data/CopperA0.png"] == Path("Item/CopperA")
        # ...and a sibling with no category still clusters, under `_other/`
        # -- nothing accounts for it.
        assert folders["assets/data/CopperB0.png"] == Path("_other/Copper/CopperB")

    def test_a_categorised_image_with_no_family_is_not_loose(self) -> None:
        # `Copper.png` has no trailing number, so before this it went to
        # `_loose/` -- adrift from the items it is one of.
        from idleonwikibot.core.export.images import _folders

        assets = [asset_record({"id": "assets/data/Copper.png", "kind": "IMAGE"})]
        folders = _folders(assets, {"assets/data/Copper.png": Category("Item")})
        assert folders["assets/data/Copper.png"] == Path("Item")

    def test_a_nested_category_stays_nested(self) -> None:
        # `Worlds/3` is two directories, not one called `Worlds_3`.
        from idleonwikibot.core.export.images import _folders

        assets = [asset_record({"id": "assets/data/Salt.png", "kind": "IMAGE"})]
        folders = _folders(assets, {"assets/data/Salt.png": Category("Worlds/3")})
        assert folders["assets/data/Salt.png"] == Path("Worlds/3")

    def test_a_rows_own_category_replaces_the_family_directory(self) -> None:
        """The card set is the grouping a reader wants.

        Without this, `Cards/Blunder Hills/CardsA/` subdivides a set by the
        spelling of the filename -- which is exactly what filing by repository
        was meant to stop doing.
        """
        from idleonwikibot.core.export.images import _folders

        assets = [
            asset_record({"id": "assets/data/CardsA0.png", "kind": "IMAGE"}),
            asset_record({"id": "assets/data/CardsA1.png", "kind": "IMAGE"}),
        ]
        categories = {
            "assets/data/CardsA0.png": Category("Cards", "Blunder Hills"),
            "assets/data/CardsA1.png": Category("Cards", "Blunder Hills"),
        }
        folders = _folders(assets, categories)
        assert folders["assets/data/CardsA0.png"] == Path("Cards/Blunder Hills")

    def test_two_families_may_share_one_card_set(self) -> None:
        """`CardsA` and `2CardsA` are two pictures of the same cards.

        The duplicate-directory guard is about two *families* landing on one
        leaf, which would mix them up. Two families landing in one set is the
        intended reading, so it must not trip -- and it did while the guard was
        written as "one directory, one family".
        """
        from idleonwikibot.core.export.images import _folders

        assets = [
            asset_record({"id": "assets/data/CardsA0.png", "kind": "IMAGE"}),
            asset_record({"id": "assets/data/CardsA1.png", "kind": "IMAGE"}),
            asset_record({"id": "assets/data/2CardsA0.png", "kind": "IMAGE"}),
            asset_record({"id": "assets/data/2CardsA1.png", "kind": "IMAGE"}),
        ]
        set_a = Category("Cards", "Blunder Hills")
        categories = {row.id: set_a for row in assets}
        folders = _folders(assets, categories)
        assert folders["assets/data/2CardsA0.png"] == Path("Cards/Blunder Hills")

    def test_a_picture_no_repository_accounts_for_goes_under_other(self) -> None:
        """The pictures worth filing are the ones tied to a repository. 73% of
        them are not, and they keep the grouping they had."""
        from idleonwikibot.core.export.images import _folders

        assets = [asset_record({"id": "assets/data/Beach.png", "kind": "IMAGE"})]
        folders = _folders(assets, {})
        assert folders["assets/data/Beach.png"] == Path("_other/_loose")


class TestTheScaleCopies:
    def test_the_1x_copies_are_left_out_of_the_export(self, tmp_path: Path) -> None:
        """Only the standard scale is exported. 2,244 images carry the 1x
        suffix.

        They stay in the catalogue, and the difference matters: `_assets.json`
        and `AssetRepo` are the inventory the asset diff reads to say what a
        patch redrew, so dropping one there would hide a redrawn 1x copy.
        Dropping it here only means nobody scrolls past a second copy.
        """
        from idleonwikibot.core.export.images import export_images, from_store

        assets = [
            asset_record({"id": "assets/data/Copper.png", "kind": "IMAGE", "hash": "aa"}),
            asset_record({"id": "assets/data/Copper_x1.png", "kind": "IMAGE", "hash": "aa"}),
        ]
        ids = {row.id: "aa" for row in assets}
        result = export_images(
            assets, {}, from_store(ids, lambda _d, _s: _PNG), tmp_path
        )
        assert result.written == 1
        assert result.scale_copies == 1
        assert not list(result.root.rglob("*_x1.png"))
