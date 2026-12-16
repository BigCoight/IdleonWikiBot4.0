"""Game data that changed while no repository reading it changed its export: an entry a
repository names, grown by one value, with the repository's rows the same."""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path

from idleonwikibot.core.coverage.changed_unread import (
    changed_entries,
    entry_readers,
    unread,
)
from idleonwikibot.repos._core.registry import all_repositories
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_mission_repo import (
    ENTRIES,
    MenagerieMissionRepo,
)


def _readers() -> Callable[[str, str], list[str]]:
    modules: dict[str, list[str]] = {}
    for repo in all_repositories():
        modules.setdefault(repo.__module__, []).append(repo.__name__)
    return entry_readers(modules, lambda section: ["EveryReader"])


def _length(version: Version, at: int) -> int:
    rows = version.section("Research")
    assert isinstance(rows, list)
    entry = rows[at]
    assert isinstance(entry, list)
    return len(entry)


def test_a_grown_entry_whose_reader_did_not_change_is_unread(cut: Callable[[int], Version]) -> None:
    old, new = cut(0), cut(1)
    found = changed_entries(old, new, ["Research"], _readers())
    still = unread({one.spelling: one.readers for one in found}, changed_repositories=())
    mission = {one.entry: one for one in found if one.spelling in still and MenagerieMissionRepo.__name__ in one.readers}
    grown = {str(at) for at in ENTRIES if _length(old, at) != _length(new, at)}
    assert grown and set(mission) == grown
    assert all(one.name and one.readers == [MenagerieMissionRepo.__name__] for one in mission.values())


def test_an_entry_whose_reader_changed_its_export_is_read(cut: Callable[[int], Version]) -> None:
    found = {one.spelling: one.readers for one in changed_entries(cut(0), cut(1), ["Research"], _readers())}
    assert not [one for one in unread(found, [MenagerieMissionRepo.__name__]).values() if MenagerieMissionRepo.__name__ in one]


def test_an_entry_nobody_names_is_read_by_every_reader_of_its_section(tmp_path: Path) -> None:
    for label, rows in (("1.00", [[1], [2]]), ("1.01", [[1], [2, 3]])):
        (tmp_path / label).mkdir()
        (tmp_path / label / "Unnamed.json").write_text(json.dumps(rows), encoding="utf-8")
    found = changed_entries(Version("1.00", tmp_path), Version("1.01", tmp_path), ["Unnamed"], _readers())
    assert [(one.entry, one.readers) for one in found] == [("1", ["EveryReader"])]
    assert unread({one.spelling: one.readers for one in found}, ["EveryReader"]) == {}
