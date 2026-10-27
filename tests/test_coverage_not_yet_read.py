"""The "Not yet read" lists: what is listed, and what is new in this build."""

from __future__ import annotations

import json
from pathlib import Path

from idleonwikibot.core.coverage import not_yet_read as nyr
from idleonwikibot.core.coverage.column_reads import ColumnReads
from idleonwikibot.repos._core.version import Version


def _version(tmp_path: Path, **sections: object) -> Version:
    directory = tmp_path / "1.22"
    directory.mkdir()
    for name, data in sections.items():
        (directory / f"{name}.json").write_text(json.dumps(data), encoding="utf-8")
    return Version("1.22", tmp_path)


def _handlers(**tables: list[str]) -> dict[str, nyr._Handler]:
    return {name: nyr._Handler("", spellings) for name, spellings in tables.items()}


def test_a_handler_read_names_its_section_depth_and_column() -> None:
    assert nyr._parsed("IslandInfobox[*][5]") == ("IslandInfobox", 1, 5)
    assert nyr._parsed("TaskShopDesc[*][*][5]") == ("TaskShopDesc", 2, 5)
    # A computed column is not one column, so it is not listed as one.
    assert nyr._parsed("TaskShopDesc[*][*]") is None


def test_a_column_the_game_reads_and_no_repository_does_is_listed(tmp_path: Path) -> None:
    version = _version(tmp_path, IslandInfobox=[[144, 65, 4, 239, 232, 0, 0]] * 17)
    reads = ColumnReads()
    for index in ("2", "3", "4"):
        reads.note("IslandInfobox", 1, index, "SailingIslandRepo")
    handlers = _handlers(
        **{
            "ActorEvents_577._customEvent_Sailing": ["IslandInfobox[*][2]", "IslandInfobox[*][6]"],
            "ActorEvents_548.init": ["IslandInfobox[*][5]"],
        }
    )
    previous = nyr._Previous("1.21", {"IslandInfobox"}, {}, {}, {("IslandInfobox", 1, 6)})
    found = nyr._unread_columns(version, reads, handlers, previous)
    assert [(one.spelling, one.rows, one.new) for one in found] == [
        ("IslandInfobox[*][5]", 17, True),
        ("IslandInfobox[*][6]", 17, False),
    ]
    assert found[0].repositories == ["SailingIslandRepo"]


def test_a_column_of_a_section_no_repository_reads_is_left_to_the_section_list(
    tmp_path: Path,
) -> None:
    version = _version(tmp_path, Unread=[[1, 2]])
    found = nyr._unread_columns(
        version, ColumnReads(), _handlers(H=["Unread[*][1]"]), nyr._Previous(None, None, None, None)
    )
    assert found == []


def test_without_the_previous_handlers_no_column_is_new(tmp_path: Path) -> None:
    # Saying "new" without having looked would be a guess presented as an answer.
    version = _version(tmp_path, Rows=[[1, 2]])
    reads = ColumnReads()
    reads.note("Rows", 1, "0", "RowRepo")
    previous = nyr._Previous("1.21", {"Rows"}, {}, None)
    found = nyr._unread_columns(version, reads, _handlers(H=["Rows[*][1]"]), previous)
    assert [one.new for one in found] == [False]


def test_the_lists_survive_their_file(tmp_path: Path) -> None:
    lists = nyr.NotYetRead(
        label="1.22",
        previous="1.21",
        compared=["sections"],
        sections=[nyr.UnreadSection("JellyUPG", 12, 4, ["H"], [], True)],
        code=[nyr.CodeEntry("chain", 50, "5>x?1:2", ["R.k"], [], False)],
        read_by_facts=3,
    )
    nyr.write(lists, tmp_path)
    assert nyr.load("1.22", tmp_path) == lists
