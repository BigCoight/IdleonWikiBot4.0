"""Tests for the repository base: dependency resolution, ordering, and lookup."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from idleonwikibot.core.extract.errors import SectionNotFound
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Count, DisplayText
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.loader import DependencyCycle, Loader
from idleonwikibot.repos._core.overrides import is_placeholder
from idleonwikibot.repos._core.version import Version


class Upgrade(Model):
    name: DisplayText = column(0)
    cost: Count = column(1)

    class Meta:
        width = 2


@pytest.fixture
def version(tmp_path: Path) -> Version:
    directory = tmp_path / "1.00"
    directory.mkdir(parents=True)
    (directory / "Upgrades.json").write_text(
        json.dumps([["First_One", "500"], ["Second_One", "700"]]), encoding="utf-8"
    )
    return Version("1.00", tmp_path)


class SpelunkingUpgradeRepo(Repository[Upgrade]):
    sections = ("Upgrades",)
    category = "Test"

    def build(self) -> None:
        for row in self.section():
            upgrade = Upgrade.from_row(row)
            self.add(upgrade.name, upgrade)


# Repository classes live at module level, as real ones do: their annotations must
# be resolvable for dependency detection to work.
BUILD_ORDER: list[str] = []


class Consumer(Repository[Upgrade]):
    upgrades: SpelunkingUpgradeRepo

    def build(self) -> None:
        self.add("copied", self.upgrades.require("First One"))


class OtherConsumer(Repository[Upgrade]):
    upgrades: SpelunkingUpgradeRepo

    def build(self) -> None: ...


class Inner(Repository[Upgrade]):
    def build(self) -> None:
        BUILD_ORDER.append("inner")


class Outer(Repository[Upgrade]):
    inner: Inner

    def build(self) -> None:
        BUILD_ORDER.append("outer")


class OptionalConsumer(Repository[Upgrade]):
    upgrades: SpelunkingUpgradeRepo | None

    def build(self) -> None:
        if self.upgrades is not None:
            self.add("copied", self.upgrades.require("First One"))


class CycleA(Repository[Upgrade]):
    partner: CycleB

    def build(self) -> None: ...


class CycleB(Repository[Upgrade]):
    partner: CycleA

    def build(self) -> None: ...


class TestContents:
    def test_builds_from_its_section(self, version: Version) -> None:
        repo = SpelunkingUpgradeRepo.load(version)
        assert len(repo) == 2
        assert repo.require("First One").cost == 500

    def test_both_views_preserve_source_order(self, version: Version) -> None:
        # Order matters: some game data is positional and the TypeScript export
        # is a list.
        repo = SpelunkingUpgradeRepo.load(version)
        assert [u.name for u in repo.as_list] == ["First One", "Second One"]
        assert list(repo.by_key) == ["First One", "Second One"]

    def test_require_raises_naming_the_repository_and_version(
        self, version: Version
    ) -> None:
        # A warning and an empty string put a broken reference on the wiki as
        # empty text.
        repo = SpelunkingUpgradeRepo.load(version)
        with pytest.raises(KeyError, match="SpelunkingUpgradeRepo"):
            repo.require("Nope")

    def test_get_returns_none_for_a_soft_lookup(self, version: Version) -> None:
        assert SpelunkingUpgradeRepo.load(version).get("Nope") is None

    def test_views_are_copies(self, version: Version) -> None:
        repo = SpelunkingUpgradeRepo.load(version)
        repo.as_list.clear()
        assert len(repo) == 2

    def test_duplicate_key_is_reported_not_silently_dropped(
        self, version: Version
    ) -> None:
        repo = SpelunkingUpgradeRepo.load(version)
        repo.add("First One", Upgrade.from_row(["Other", "1"]))
        assert any("duplicate key" in w for w in version.warnings)

    def test_missing_section_raises(self, tmp_path: Path) -> None:
        directory = tmp_path / "1.00"
        directory.mkdir(parents=True)
        with pytest.raises(SectionNotFound, match="Upgrades"):
            SpelunkingUpgradeRepo.load(Version("1.00", tmp_path))


class TestDependencies:
    def test_annotated_attributes_are_resolved_and_assigned(
        self, version: Version
    ) -> None:
        assert Consumer.load(version).require("copied").cost == 500

    def test_dependencies_are_declared_by_annotation(self) -> None:
        assert Consumer.dependencies() == {"upgrades": SpelunkingUpgradeRepo}

    def test_configuration_annotations_are_not_dependencies(self) -> None:
        assert SpelunkingUpgradeRepo.dependencies() == {}

    def test_a_dependency_is_built_once_and_shared(self, version: Version) -> None:
        loader = Loader(version)
        assert loader.get(Consumer).upgrades is loader.get(OtherConsumer).upgrades

    def test_dependencies_are_built_before_the_dependent(
        self, version: Version
    ) -> None:
        BUILD_ORDER.clear()
        Loader(version).get(Outer)
        assert BUILD_ORDER == ["inner", "outer"]

    def test_a_cycle_fails_loudly_naming_the_chain(self, version: Version) -> None:
        with pytest.raises(DependencyCycle, match="CycleA"):
            Loader(version).get(CycleA)

    def test_unresolvable_annotations_raise_rather_than_dropping_a_dependency(
        self, version: Version
    ) -> None:
        # A locally-defined repository cannot have its annotations resolved.
        # Silently returning no dependencies would leave the attribute unset and
        # surface as a confusing AttributeError much later.
        class Local(Repository[Upgrade]):
            upgrades: DefinedNowhere  # type: ignore[name-defined] # noqa: F821

            def build(self) -> None: ...

        with pytest.raises(TypeError, match="module level"):
            Local.dependencies()


class TestABuildOlderThanItsData:
    @pytest.fixture
    def empty(self, tmp_path: Path) -> Version:
        (tmp_path / "1.00").mkdir(parents=True)
        return Version("1.00", tmp_path)

    def test_a_missing_dependency_section_is_the_dependent_missing(
        self, empty: Version
    ) -> None:
        # `ItemRepo`'s own sections exist in a 2.36 build; `EquipmentSets`,
        # which one of its dependencies reads, does not.
        assert Consumer(empty).missing_section() == "Upgrades"
        assert not Consumer(empty).sections_present()

    def test_an_optional_dependency_is_none_when_its_sections_are_absent(
        self, empty: Version
    ) -> None:
        assert OptionalConsumer(empty).sections_present()
        assert OptionalConsumer.load(empty).upgrades is None

    def test_an_optional_dependency_is_built_when_they_are_present(
        self, version: Version
    ) -> None:
        assert OptionalConsumer.load(version).require("copied").cost == 500

    def test_an_optional_dependency_is_not_a_required_one(self) -> None:
        assert OptionalConsumer.dependencies() == {}
        assert OptionalConsumer.optional_dependencies() == {
            "upgrades": SpelunkingUpgradeRepo
        }


class TestVersionIndependence:
    def test_two_versions_produce_separate_repositories(self, tmp_path: Path) -> None:
        """Repositories holding data in class state cannot do this: comparing
        means overwriting one version's parse with the other's."""
        for name, cost in (("1.00", "500"), ("1.01", "900")):
            directory = tmp_path / name
            directory.mkdir()
            (directory / "Upgrades.json").write_text(
                json.dumps([["First_One", cost]]), encoding="utf-8"
            )

        old = SpelunkingUpgradeRepo.load(Version("1.00", tmp_path))
        new = SpelunkingUpgradeRepo.load(Version("1.01", tmp_path))

        assert old.require("First One").cost == 500
        assert new.require("First One").cost == 900


class TestPlaceholders:
    """Padding rows stay in the ordered view and out of the keyed one.

    The game indexes into these arrays, so dropping a placeholder outright would
    shift every later entry. Keying them serves nothing, and several rows named
    FILLER would collide with each other.
    """

    @pytest.fixture
    def padded(self, tmp_path: Path) -> Version:
        directory = tmp_path / "1.00"
        directory.mkdir(parents=True)
        (directory / "Upgrades.json").write_text(
            json.dumps(
                [
                    ["Real_One", "500"],
                    ["UNDER_CONSTRUCTION", "0"],
                    ["UNDER_CONSTRUCTION", "0"],
                    ["Another_Real", "700"],
                    ["FILLER", "0"],
                ]
            ),
            encoding="utf-8",
        )
        return Version("1.00", tmp_path)

    def test_ordered_view_keeps_every_row(self, padded: Version) -> None:
        assert len(SpelunkingUpgradeRepo.load(padded).as_list) == 5

    def test_positions_are_preserved(self, padded: Version) -> None:
        names = [u.name for u in SpelunkingUpgradeRepo.load(padded).as_list]
        assert names[3] == "Another Real"

    def test_keyed_view_excludes_them(self, padded: Version) -> None:
        assert list(SpelunkingUpgradeRepo.load(padded).by_key) == ["Real One", "Another Real"]

    def test_repeated_placeholders_do_not_warn(self, padded: Version) -> None:
        SpelunkingUpgradeRepo.load(padded)
        assert padded.warnings == []

    def test_real_duplicates_still_warn(self, tmp_path: Path) -> None:
        directory = tmp_path / "1.00"
        directory.mkdir(parents=True)
        (directory / "Upgrades.json").write_text(
            json.dumps([["Same", "1"], ["Same", "2"]]), encoding="utf-8"
        )
        version = Version("1.00", tmp_path)
        SpelunkingUpgradeRepo.load(version)
        assert any("duplicate key" in w for w in version.warnings)

    def test_matching_ignores_case_and_spacing(self) -> None:
        assert is_placeholder("  Under Construction ")
        assert is_placeholder("filler")
        assert not is_placeholder("Copper Ore")

    def test_a_duplicate_row_still_reaches_the_ordered_view(
        self, tmp_path: Path
    ) -> None:
        """Dropping it would shift every later index.

        The keyed view keeps the first; the ordered view keeps both.
        """
        directory = tmp_path / "1.00"
        directory.mkdir(parents=True)
        (directory / "Upgrades.json").write_text(
            json.dumps([["Same", "1"], ["Same", "2"], ["Other", "3"]]),
            encoding="utf-8",
        )
        repo = SpelunkingUpgradeRepo.load(Version("1.00", tmp_path))
        assert len(repo.as_list) == 3
        assert [u.cost for u in repo.as_list] == [1, 2, 3]
        assert len(repo.by_key) == 2
        assert repo.require("Same").cost == 1
