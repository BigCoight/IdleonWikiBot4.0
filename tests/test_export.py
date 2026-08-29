"""Tests for the JSON exporter."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from idleonwikibot.core.export.json_export import compact, export_repository
from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import Count, DisplayText
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.version import Version


class Widget(Model):
    name: DisplayText = column(0)
    cost: Count = column(1)

    class Meta:
        width = 2


class WidgetRepo(Repository[Widget]):
    sections = ("Widgets",)
    category = "Worlds/6"

    def build(self) -> None:
        for row in self.section():
            widget = Widget.from_row(row)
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
        assert (root / "repo/Worlds/6/WidgetRepo.json").is_file()
        assert (root / "list/Worlds/6/WidgetRepo.json").is_file()

    def test_keyed_view_omits_placeholders(
        self, version: Version, tmp_path: Path
    ) -> None:
        root = tmp_path / "out"
        export_repository(WidgetRepo.load(version), root)
        keyed = json.loads(
            (root / "repo/Worlds/6/WidgetRepo.json").read_text(encoding="utf-8")
        )
        assert list(keyed) == ["Real One", "Other"]

    def test_ordered_view_keeps_them(self, version: Version, tmp_path: Path) -> None:
        root = tmp_path / "out"
        export_repository(WidgetRepo.load(version), root)
        ordered = json.loads(
            (root / "list/Worlds/6/WidgetRepo.json").read_text(encoding="utf-8")
        )
        assert len(ordered) == 3
        assert ordered[1]["name"] == "FILLER"

    def test_exported_keys_are_camel_case(
        self, version: Version, tmp_path: Path
    ) -> None:
        root = tmp_path / "out"
        export_repository(WidgetRepo.load(version), root)
        keyed = json.loads(
            (root / "repo/Worlds/6/WidgetRepo.json").read_text(encoding="utf-8")
        )
        assert set(keyed["Real One"]) == {"name", "cost"}

    def test_category_becomes_the_directory(
        self, version: Version, tmp_path: Path
    ) -> None:
        root = tmp_path / "out"
        written = export_repository(WidgetRepo.load(version), root)
        assert all("Worlds" in str(p) and "6" in str(p) for p in written)


def _archived_labels() -> list[str]:
    """Every capture the archive currently holds, oldest first.

    Not a hard-coded pair: Task 31 found this test pinned to ``["1.19",
    "1.20a"]``, and when 1.19 was destroyed (decision 140) the parametrized
    case for it failed with nothing to test. Asking the archive means the
    case list follows what actually exists -- one entry today, and it grows
    by itself the day a second capture lands, rather than someone
    remembering to edit this string.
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
        """
        from idleonwikibot.repos.registry import all_repositories

        version = Version(label)
        for repo_class in all_repositories():
            if not repo_class(version).sections_present():
                continue
            said = len(version.warnings)
            repo = repo_class.load(version)
            if len(repo) > 0:
                continue
            assert len(version.warnings) > said, (
                f"{repo_class.__name__} built empty on {label} and recorded no "
                f"problem saying why"
            )

    def test_lookup_by_name_is_case_insensitive(self) -> None:
        from idleonwikibot.repos.registry import by_name

        assert by_name("seedinforepo").__name__ == "SeedInfoRepo"

    def test_unknown_name_lists_what_exists(self) -> None:
        from idleonwikibot.repos.registry import by_name

        with pytest.raises(KeyError, match="SeedInfoRepo"):
            by_name("NotARepo")
