"""Tests for the JSON exporter."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from idleonwikibot.core.export import run
from idleonwikibot.core.export.json_export import compact, export_repository
from idleonwikibot.core.export.run import export_all
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Count, DisplayText
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.version import Version


class Widget(Model):
    name: DisplayText = column(0)
    cost: Count = column(1)

    class Meta:
        width = 2


class WidgetRepo(Repository[Widget]):
    rows = Section(Widget, "Widgets")
    place = Place("Sneaking")

    def build(self) -> None:
        for widget in self.rows.values():
            self.add(widget.name, widget)


@pytest.fixture
def version(tmp_path: Path) -> Version:
    directory = tmp_path / "1.19"
    directory.mkdir(parents=True)
    (directory / "Widgets.json").write_text(
        json.dumps([["Real_One", "500"], ["FILLER", "0"], ["Other", "700"]]),
        encoding="utf-8",
    )
    return Version("1.19", tmp_path)


class TestCompactEncoder:
    def test_short_scalar_containers_go_on_one_line(self) -> None:
        assert compact({"a": 1, "b": 2}) == '{"a": 1, "b": 2}'
        assert compact([1, 2, 3]) == "[1, 2, 3]"

    def test_nested_containers_break(self) -> None:
        assert "\n" in compact({"a": {"b": 1}, "c": {"d": 2}})

    def test_long_containers_break(self) -> None:
        assert "\n" in compact(list(range(40)))

    def test_integral_floats_stay_integers(self) -> None:
        # Otherwise every version would diff over 1000.0 versus 1000.
        assert compact({"n": 1000.0}) == '{"n": 1000}'

    def test_non_ascii_survives(self) -> None:
        assert compact({"n": "₣"}) == '{"n": "₣"}'

    def test_empty_containers(self) -> None:
        assert compact({}) == "{}"
        assert compact([]) == "[]"


class TestExport:
    def test_writes_both_views(self, version: Version, tmp_path: Path) -> None:
        root = tmp_path / "out"
        written = export_repository(WidgetRepo.load(version), root)
        assert len(written) == 2
        assert (root / "repo/World 6/Sneaking/WidgetRepo.json").is_file()
        assert (root / "list/World 6/Sneaking/WidgetRepo.json").is_file()

    def test_keyed_view_omits_placeholders(
        self, version: Version, tmp_path: Path
    ) -> None:
        root = tmp_path / "out"
        export_repository(WidgetRepo.load(version), root)
        keyed = json.loads(
            (root / "repo/World 6/Sneaking/WidgetRepo.json").read_text(encoding="utf-8")
        )
        assert list(keyed) == ["Real One", "Other"]

    def test_ordered_view_keeps_them(self, version: Version, tmp_path: Path) -> None:
        root = tmp_path / "out"
        export_repository(WidgetRepo.load(version), root)
        ordered = json.loads(
            (root / "list/World 6/Sneaking/WidgetRepo.json").read_text(encoding="utf-8")
        )
        assert len(ordered) == 3
        assert ordered[1]["name"] == "FILLER"

    def test_exported_keys_are_camel_case(self, version: Version, tmp_path: Path) -> None:
        root = tmp_path / "out"
        export_repository(WidgetRepo.load(version), root)
        keyed = json.loads(
            (root / "repo/World 6/Sneaking/WidgetRepo.json").read_text(encoding="utf-8")
        )
        assert set(keyed["Real One"]) == {"name", "cost"}

    def test_the_place_becomes_the_directory(
        self, version: Version, tmp_path: Path
    ) -> None:
        root = tmp_path / "out"
        written = export_repository(WidgetRepo.load(version), root)
        assert all(p.parent.parts[-2:] == ("World 6", "Sneaking") for p in written)


class TestReplacement:
    """A full export replaces ``repo/``, ``list/`` and ``ts/``; it never merges."""

    @staticmethod
    def _earlier_run(root: Path) -> dict[str, Path]:
        """Files an earlier export left, and files other commands keep beside them."""
        files = {
            folder: root / folder / "Worlds" / "OldName.json"
            for folder in ("repo", "list", "ts", "changelog", "logic", "wikitext")
        }
        for path in files.values():
            path.parent.mkdir(parents=True)
            path.write_text("earlier", encoding="utf-8")
        return files

    @pytest.fixture(autouse=True)
    def only_widgets(self, monkeypatch: pytest.MonkeyPatch) -> None:
        """The registry, for these tests, is the one repository they build."""
        monkeypatch.setattr(run, "all_repositories", lambda: [WidgetRepo])
        monkeypatch.setattr(run, "by_name", lambda name: WidgetRepo)

    def test_a_file_from_an_earlier_export_does_not_survive(
        self, version: Version, tmp_path: Path
    ) -> None:
        root = tmp_path / "1.19"
        files = self._earlier_run(root)
        export_all(version, root, newest=True)
        for folder in ("repo", "list", "ts"):
            assert not files[folder].exists(), folder
        assert (root / "repo/World 6/Sneaking/WidgetRepo.json").is_file()

    def test_what_other_commands_write_is_left_alone(
        self, version: Version, tmp_path: Path
    ) -> None:
        root = tmp_path / "1.19"
        files = self._earlier_run(root)
        export_all(version, root)
        for folder in ("changelog", "logic", "wikitext"):
            assert files[folder].read_text(encoding="utf-8") == "earlier", folder

    def test_without_typescript_the_ts_folder_is_not_touched(
        self, version: Version, tmp_path: Path
    ) -> None:
        root = tmp_path / "1.19"
        files = self._earlier_run(root)
        export_all(version, root, typescript=False)
        assert files["ts"].exists()
        assert not files["repo"].exists()

    def test_an_older_build_gets_no_typescript_and_no_search_index(
        self, version: Version, tmp_path: Path
    ) -> None:
        root = tmp_path / "1.19"
        export_all(version, root, newest=False)
        assert not (root / "ts").exists()
        assert not (root / "find.sqlite").exists()

    def test_the_newest_build_gets_both(self, version: Version, tmp_path: Path) -> None:
        root = tmp_path / "1.19"
        export_all(version, root, newest=True)
        assert (root / "ts").is_dir()
        assert (root / "find.sqlite").is_file()

    def test_one_repository_replaces_nothing(
        self, version: Version, tmp_path: Path
    ) -> None:
        root = tmp_path / "1.19"
        files = self._earlier_run(root)
        export_all(version, root, only="WidgetRepo")
        assert all(path.exists() for path in files.values())


def _archived_labels() -> list[str]:
    """Every capture the archive currently holds, oldest first.

    Asked of the archive rather than written down. A label in a test file is
    lost the same day the capture is: a pinned pair fails with nothing to test
    when one half of it is gone, where an asked-for list simply gets shorter.
    The case list therefore follows what exists, and grows by one every capture,
    which is why these carry the ``archive`` marker.
    """
    from idleonwikibot.core.store.archive import Archive
    from idleonwikibot.paths import SECTIONS_ROOT

    # By the name `sections/` holds, which is the label for a capture made by
    # `update` and the short hash for one made by the depot sweep -- a swept
    # build has no name until the run that fetched it ends. A capture whose
    # sections have been cleaned away is left out: there is nothing to build.
    names = []
    for entry in Archive().entries():
        for name in (entry.label, entry.directory):
            if (SECTIONS_ROOT / name).is_dir():
                names.append(name)
                break
    return names


class TestRegistry:
    @pytest.mark.archive
    @pytest.mark.parametrize("label", _archived_labels())
    def test_every_registered_repository_builds(self, label: str) -> None:
        """A repository in the registry that cannot build is a broken export.

        Run against every capture the archive holds, skipping the tables a
        capture has not got. That is not a loosening: a table added to the
        game after a build was taken is genuinely absent from it -- a repo
        reading World 7 data is absent from a capture that predates World 7
        -- and the export skips such a repository for the same reason.
        Checking every capture (rather than one) keeps the guarantee whole
        for whichever tables did exist at each point.

        A table can also be *present and too short*, which the section check
        cannot see. `SushiRepo` reads `Research` at rows 30 to 37, and on the
        builds recovered from Steam on 2026-08-28 -- back to 1.05 -- `Research`
        does not reach row 37, so the repo records a problem and builds nothing.
        That is the right behaviour and not a broken export. So an empty build
        is allowed only when the repository said why: empty and silent is still
        a failure, which is the guarantee this test exists for.

        **Which problem is whose is read off the problem, never off a count.**
        A repository is built once per version and cached, and one of them --
        `StatBonusRepo` -- sweeps the loader and builds every other before this loop
        reaches any of them. Counting how far the warning list moved across a
        `load` therefore measures nothing: by then the work is done and the count
        stands still. What the test reports next is a repository that explained
        itself in full, called silent on whichever capture happens to hold a
        table too short for it -- a property of the game's rows deciding whether
        the suite is green.
        """
        from idleonwikibot.core.extract.errors import StaleSection
        from idleonwikibot.repos._core.registry import all_repositories

        version = Version(label)
        for repo_class in all_repositories():
            if not repo_class(version).sections_present():
                continue
            try:
                repo = repo_class.load(version)
            except StaleSection:
                # The loudest form of saying why: the section is an older shape
                # than the reader, and the refusal names the command that brings
                # that one capture current. Skipping the whole capture instead
                # would take the other 176 repositories out of the run with it.
                continue
            if len(repo) > 0:
                continue
            sections = tuple(getattr(repo_class, "sections", ()) or ())
            assert any(
                any(section in problem for section in sections)
                for problem in version.warnings
            ), (
                f"{repo_class.__name__} built empty on {label} and recorded no "
                f"problem naming any of {sections or '(nothing declared)'}"
            )

    def test_lookup_by_name_is_case_insensitive(self) -> None:
        from idleonwikibot.repos._core.registry import by_name

        assert by_name("farmingseedrepo").__name__ == "FarmingSeedRepo"

    def test_unknown_name_lists_what_exists(self) -> None:
        from idleonwikibot.repos._core.registry import by_name

        with pytest.raises(KeyError, match="FarmingSeedRepo"):
            by_name("NotARepo")


class ReadsDifferently(Repository[Widget]):
    """Its section exists, and holds a shape the repository does not expect."""

    sections = ("Widgets",)
    place = Place("Sneaking")

    def build(self) -> None:
        raise KeyError("vip_membership_star_talent")


class TestAnOldBuild:
    @pytest.fixture(autouse=True)
    def registry(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setattr(
            run, "all_repositories", lambda: [ReadsDifferently, WidgetRepo]
        )

    def test_a_tolerant_export_records_the_failure_and_goes_on(
        self, version: Version, tmp_path: Path
    ) -> None:
        # April 2021's RandoListRepo raises on a missing entry; the other 139
        # repositories still export.
        summary = export_all(version, tmp_path / "out", typescript=False, tolerant=True)
        assert [one.name for one in summary.built] == ["WidgetRepo"]
        assert "vip_membership_star_talent" in summary.failed["ReadsDifferently"]

    def test_an_ordinary_export_still_raises(
        self, version: Version, tmp_path: Path
    ) -> None:
        with pytest.raises(KeyError):
            export_all(version, tmp_path / "out", typescript=False)

    def test_a_missing_section_is_recorded_by_name(self, tmp_path: Path) -> None:
        (tmp_path / "1.00").mkdir()
        summary = export_all(
            Version("1.00", tmp_path), tmp_path / "out", typescript=False
        )
        assert summary.lacking == {"ReadsDifferently": "Widgets", "WidgetRepo": "Widgets"}
