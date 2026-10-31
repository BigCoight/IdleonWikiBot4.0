"""The data catalogue, read from the repositories' own declarations."""

from __future__ import annotations

import json
from pathlib import Path

from idleonwikibot.core.app import catalogue
from idleonwikibot.repos._core.registry import all_repositories


def test_every_repository_has_an_entry_with_its_source_stamp() -> None:
    entries = catalogue.entries()
    assert set(entries) == {cls.__name__ for cls in all_repositories()}
    assert entries["StatBonusRepo"].source == "derived"
    assert entries["StatBonusRepo"].files[0].endswith("repos/plumbing/bonus_index/stat_bonus_repo.py")


def test_bonus_finds_the_stat_bonus_repository_first() -> None:
    found = catalogue.search("bonus")
    assert found[0].name == "StatBonusRepo"
    assert "subjects/account/upgrade_vault.py" in found[0].wiki


def test_a_search_reads_descriptions_after_names() -> None:
    names = [entry.name for entry in catalogue.search("bonus")]
    lowered = [name.lower() for name in names]
    assert all("bonus" in name for name in lowered[:30])


def test_health_is_a_row_count_per_build_and_absent_where_a_build_has_none(tmp_path: Path) -> None:
    for label, rows in (("1.21", {"A": {}}), ("1.22", {"A": {"k": 1}, "B": {"k": 1}})):
        for name, data in rows.items():
            path = tmp_path / label / "repo" / "Cat" / f"{name}.json"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(data), encoding="utf-8")
    (tmp_path / "latest" / "repo").mkdir(parents=True)
    assert catalogue.builds(tmp_path) == ["1.21", "1.22"]
    assert [(one.label, one.rows) for one in catalogue.health(tmp_path, "B")] == [
        ("1.21", None),
        ("1.22", 1),
    ]
