"""A cache file written by parallel workers."""

from __future__ import annotations

from pathlib import Path

from idleonwikibot.core.store import generated_files


def test_a_cache_is_replaced_whole(tmp_path: Path) -> None:
    kept = tmp_path / "cache" / "queries.json"
    generated_files.keep_cache(kept, "[1]")
    generated_files.keep_cache(kept, "[2]")
    assert kept.read_text(encoding="utf-8") == "[2]"
    assert [one.name for one in kept.parent.iterdir()] == [kept.name]


def test_a_write_that_loses_the_race_leaves_no_file_aside(tmp_path: Path) -> None:
    # An open handle refuses the rename on Windows, as another worker's replace does.
    kept = tmp_path / "queries.json"
    kept.write_text("[1]", encoding="utf-8")
    with kept.open(encoding="utf-8"):
        generated_files.keep_cache(kept, "[2]")
    assert kept.read_text(encoding="utf-8") in ("[1]", "[2]")
    assert [one.name for one in tmp_path.iterdir()] == [kept.name]
