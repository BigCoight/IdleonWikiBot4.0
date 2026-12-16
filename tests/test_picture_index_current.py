"""A picture index records what it was built from, and one built from another build or other rules is refused."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from idleonwikibot.core.wiki import picture_stamp
from idleonwikibot.core.wiki.picture_stamp import StaleIndex
from idleonwikibot.views import picture_index
from idleonwikibot.views.picture_index import MissingIndex
from idleonwikibot.views.picture_index_build import Built, write


def test_a_fresh_index_is_current_and_names_its_file_list_time(tmp_path: Path) -> None:
    write(Built({}, []), "1.00", tmp_path, picture_stamp.stamp("2026-01-01T00:00:00+00:00"))
    assert picture_stamp.current("1.00", tmp_path) == "2026-01-01T00:00:00+00:00"


def test_a_missing_index_names_the_command_that_builds_it(tmp_path: Path) -> None:
    with pytest.raises(MissingIndex, match="wiki-pictures --version 1.00"):
        picture_stamp.current("1.00", tmp_path)


def _payload(built: dict[str, object]) -> dict[str, object]:
    rows: dict[str, object] = {}
    return {"_generated": built, "rows": rows}


@pytest.mark.parametrize("stamp", [{"from": "0.99"}, {"rules": "older rules"}, {"rules": None}])
def test_an_index_from_another_build_or_other_rules_is_stale(tmp_path: Path, stamp: dict[str, object]) -> None:
    built: dict[str, object] = {"from": "1.00", "rules": picture_stamp.rules_digest()}
    (tmp_path / "1.00").mkdir()
    (tmp_path / "1.00" / picture_index.INDEX).write_text(json.dumps(_payload(built | stamp)), encoding="utf-8")
    with pytest.raises(StaleIndex, match="wiki-pictures --version 1.00"):
        picture_stamp.current("1.00", tmp_path)
