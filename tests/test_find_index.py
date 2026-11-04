"""The search index of a build, and the forms a typed number can take."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from idleonwikibot.core.app import find
from idleonwikibot.core.export.find_index import INDEX_FILE, build_index, stale


def _write(path: Path, payload: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload), encoding="utf-8")


@pytest.fixture
def build(tmp_path: Path) -> Path:
    sections = tmp_path / "sections"
    exported = tmp_path / "exported"
    _write(sections / "CompanionDB.json", [[1, 2], [350, "x"], ["54", True, None, ""]])
    _write(sections / "ItemNamesLANG.json", ["Spiritlord_Horn_Chain", "Other"])
    _write(
        exported / "repo" / "Item" / "ItemRepo.json",
        {"EquipmentKeychain29": {"displayName": "Spiritlord Horn Chain", "uq1": 0.54}},
    )
    _write(exported / "repo" / "Misc" / "WeightFacts.json", {"legacy": {"weights": [350, 12]}})
    _write(
        exported / "logic" / "_rules.json",
        {"Fn.Rule": {"formula": 'x = 100 - 46\nreturn "Birthday" + 7', "calls": []}},
    )
    build_index("1.22", sections, exported)
    return exported


def _owners(result: find.Result, form: str) -> set[str]:
    return {group.owner for group in result.groups if group.form == form}


def test_the_index_holds_what_each_source_gave(build: Path) -> None:
    held = find.search(build, "1.22", "12").held
    assert held["sections"] == 2
    assert held["repositories"] == 2
    assert held["rules"] is True
    assert held["handlers"] is False


def test_a_number_is_found_as_stored_in_a_section_cell_a_string_cell_and_a_row(build: Path) -> None:
    result = find.search(build, "1.22", "350")
    assert _owners(result, "stored") == {"CompanionDB", "Misc/WeightFacts"}
    assert {hit["path"] for group in result.groups for hit in group.hits} >= {"1/0", "legacy/weights/0"}


def test_a_percentage_finds_the_stored_fraction_and_the_reciprocal(build: Path) -> None:
    fraction = find.search(build, "1.22", "54")
    assert "Item/ItemRepo" in _owners(fraction, "fraction")
    reciprocal = find.search(build, "1.22", "0.28")
    assert "Misc/WeightFacts" in _owners(reciprocal, "percent-reciprocal")
    assert "CompanionDB" in _owners(reciprocal, "percent-reciprocal")


def test_a_hundred_minus_is_found_in_a_rule_literal(build: Path) -> None:
    result = find.search(build, "1.22", "54")
    rule = [g for g in result.groups if g.kind == "rule"]
    assert [g.form for g in rule] == ["complement"]
    assert rule[0].hits[0]["path"] == "L1"
    assert rule[0].hits[0]["link"] == "/rules?version=1.22&q=Fn.Rule"


def test_a_hit_is_listed_under_the_first_form_that_finds_it(build: Path) -> None:
    result = find.search(build, "1.22", "350")
    seen = [(g.owner, hit["path"]) for g in result.groups for hit in g.hits]
    assert len(seen) == len(set(seen))


def test_a_string_is_found_with_underscores_read_as_spaces(build: Path) -> None:
    result = find.search(build, "1.22", "spiritlord horn chain")
    assert result.kind == "text"
    assert {g.owner for g in result.groups} == {"ItemNamesLANG", "Item/ItemRepo"}
    assert next(g for g in result.groups if g.owner == "Item/ItemRepo").hits[0]["link"] == (
        "/data?version=1.22&repo=Item/ItemRepo&q=EquipmentKeychain29"
    )


def test_a_row_opens_with_every_field(build: Path) -> None:
    assert find.row_of(build, "Item/ItemRepo", "EquipmentKeychain29") == {
        "displayName": "Spiritlord Horn Chain",
        "uq1": 0.54,
    }


def test_a_build_without_an_index_names_the_command(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError, match="export --version 1.22"):
        find.search(tmp_path, "1.22", "1")


def test_the_index_is_stale_when_a_logic_file_is_newer(build: Path) -> None:
    assert not stale(build)
    rules = build / "logic" / "_rules.json"
    rules.write_text(rules.read_text(encoding="utf-8"), encoding="utf-8")
    index = build / INDEX_FILE
    old = index.stat().st_mtime - 10
    import os

    os.utime(index, (old, old))
    assert stale(build)


def test_windows_follow_the_digits_typed() -> None:
    by_form = {one.form: one for one in find.windows("0.28")}
    assert by_form["percent-reciprocal"].low < 350 < by_form["percent-reciprocal"].high
    assert by_form["rounded"].low == pytest.approx(0.275)
    assert by_form["rounded"].high == pytest.approx(0.29)
    assert find.windows("not a number") == []
    assert {one.form for one in find.windows("0")} >= {"stored"}


def test_an_older_build_is_indexed_on_demand_one_at_a_time(build: Path, tmp_path: Path) -> None:
    exported = build.parent
    kept = build / INDEX_FILE
    kept.rename(tmp_path / "moved.sqlite")
    scratch = tmp_path / "find"
    (scratch / "1.21").mkdir(parents=True)
    (scratch / "1.21" / INDEX_FILE).write_bytes(b"")
    folder = find.index_for(build.name, exported, tmp_path / "no-sections", scratch)
    assert folder == scratch / build.name
    assert find.search(folder, build.name, "350").total
    assert not (scratch / "1.21").exists()
    assert not kept.exists()
