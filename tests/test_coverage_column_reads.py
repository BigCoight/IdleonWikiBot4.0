"""Which columns the repositories read, recorded as they build."""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path
from types import SimpleNamespace

import pytest

from idleonwikibot.core.coverage.column_reads import WHOLE, RecordingVersion, record_reads
from idleonwikibot.repos._core.version import Version


def _version(tmp_path: Path, **sections: object) -> RecordingVersion:
    directory = tmp_path / "1.22"
    directory.mkdir()
    for name, data in sections.items():
        (directory / f"{name}.json").write_text(json.dumps(data), encoding="utf-8")
    return RecordingVersion("1.22", tmp_path)


def test_an_index_read_is_its_depth_and_column(tmp_path: Path) -> None:
    # `IslandInfobox[*][5]`: a row picked at run time, then column 5.
    version = _version(tmp_path, IslandInfobox=[[144, 65, 4, 239, 232, 0, 0]])
    assert version.section("IslandInfobox")[0][5] == 0
    assert version.reads.reads_column("IslandInfobox", 1, 5)
    assert not version.reads.reads_column("IslandInfobox", 1, 6)


def test_a_row_walked_whole_reads_every_column(tmp_path: Path) -> None:
    # A row unpacked into a model reaches every column, so it is not reported
    # as unread column by column.
    version = _version(tmp_path, Rows=[[1, 2, 3], [4, 5, 6]])
    for row in version.section("Rows"):
        list(row)
    assert WHOLE in version.reads.read["Rows"][1]
    assert version.reads.reads_column("Rows", 1, 2)


def test_a_negative_index_is_the_column_it_reaches(tmp_path: Path) -> None:
    version = _version(tmp_path, Rows=[[1, 2, 3]])
    assert version.section("Rows")[0][-1] == 3
    assert version.reads.reads_column("Rows", 1, 2)


def test_a_mapping_section_records_the_lists_inside_it(tmp_path: Path) -> None:
    version = _version(tmp_path, DropTables={"Tab1": [["Copper", 1]]})
    assert version.section("DropTables")["Tab1"][0][1] == 1
    assert version.reads.reads_column("DropTables", 2, 1)


def test_a_read_is_credited_to_the_repository_building(tmp_path: Path) -> None:
    version = _version(tmp_path, Rows=[[1, 2]])
    version._loader = SimpleNamespace(building=["OuterRepo", "InnerRepo"])  # type: ignore[attr-defined]
    version.section("Rows")[0][1]
    assert version.reads.readers("Rows") == ["InnerRepo"]


def test_a_problem_is_filed_under_the_repository_building(tmp_path: Path) -> None:
    # A dependency's problem is its own, not its dependent's.
    (tmp_path / "1.22").mkdir()
    version = Version("1.22", tmp_path)
    version._loader = SimpleNamespace(building=["OuterRepo", "InnerRepo"])  # type: ignore[attr-defined]
    version.problem("row 3 has no name")
    assert version.problems_by_repository() == {"InnerRepo": ["row 3 has no name"]}
    assert version.warnings == ["row 3 has no name"]


#: Records the reads of every repository of the newest build (about 90 seconds).
@pytest.mark.archive
def test_the_sailing_islands_read_three_columns_of_their_box(
    newest: Callable[[], Version],
) -> None:
    # The game reads `IslandInfobox[*][0]`, `[1]`, `[5]` and `[6]` as well; the
    # repository reads the artifact columns only.
    version = newest()
    reads = record_reads(version.version, version.sections_root)
    assert reads.failed == {}
    level = reads.read["IslandInfobox"][1]
    assert set(level) == {"2", "3", "4"}
    assert level["2"] == {"SailingIslandRepo"}
