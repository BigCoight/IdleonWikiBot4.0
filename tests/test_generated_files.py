"""An older build's JSON reads the same compacted as plain, and only older builds are compacted."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from idleonwikibot.core.store import generated_files, older_builds


def _write(path: Path, value: object) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value), encoding="utf-8")
    return path


def test_a_compacted_file_reads_as_the_plain_one(tmp_path: Path) -> None:
    path = _write(tmp_path / "s" / "ItemDefs.json", {"a": [1, 2]})
    plain = path.read_bytes()
    generated_files.compact(path)
    assert not path.exists()
    assert generated_files.compacted(path).is_file()
    assert generated_files.exists(path)
    assert generated_files.read_bytes(path) == plain
    assert generated_files.read_json(path) == {"a": [1, 2]}


def test_a_plain_file_wins_over_a_compacted_one(tmp_path: Path) -> None:
    path = _write(tmp_path / "x.json", [1])
    generated_files.compact(path)
    _write(path, [2])
    assert generated_files.read_json(path) == [2]


def test_listing_names_each_file_once_by_its_plain_name(tmp_path: Path) -> None:
    folder = tmp_path / "repo"
    generated_files.compact(_write(folder / "A" / "One.json", 1))
    _write(folder / "Two.json", 2)
    assert generated_files.json_files(folder) == [folder / "Two.json"]
    assert generated_files.json_files(folder, recursive=True) == [folder / "A" / "One.json", folder / "Two.json"]
    assert generated_files.json_files(tmp_path / "absent") == []


def test_a_missing_file_is_refused(tmp_path: Path) -> None:
    assert not generated_files.exists(tmp_path / "none.json")
    with pytest.raises(FileNotFoundError):
        generated_files.read_bytes(tmp_path / "none.json")


def test_a_json_file_is_never_placed(tmp_path: Path) -> None:
    with pytest.raises(ValueError):
        generated_files.place(tmp_path / "x.json")
    assert generated_files.place(tmp_path / "images") == tmp_path / "images"


def test_only_older_builds_are_compacted(tmp_path: Path) -> None:
    sections, exported = tmp_path / "sections", tmp_path / "exported"
    for label in ("1.23", "1.24"):
        _write(sections / label / "ItemDefs.json", [label])
        _write(exported / label / "repo" / "Items" / "ItemRepo.json", {})
        _write(exported / label / "problems.json", {})
    _write(exported / "latest" / "repo" / "ItemRepo.json", {})
    found = older_builds.uncompacted(sections, exported, "1.24")
    assert found == [sections / "1.23" / "ItemDefs.json", exported / "1.23" / "repo" / "Items" / "ItemRepo.json"]


def test_retiring_a_build_compacts_it_and_drops_its_typescript(tmp_path: Path) -> None:
    sections, exported = tmp_path / "sections", tmp_path / "exported"
    _write(sections / "1.23" / "ItemDefs.json", ["x"])
    (exported / "1.23" / older_builds.TYPESCRIPT).mkdir(parents=True)
    (exported / "1.23" / older_builds.TYPESCRIPT / "a.ts").write_text("x", encoding="utf-8")
    older_builds.retire("1.23", sections, exported)
    assert not (exported / "1.23" / older_builds.TYPESCRIPT).exists()
    assert generated_files.read_json(sections / "1.23" / "ItemDefs.json") == ["x"]
    assert not older_builds.uncompacted(sections, exported, None)
