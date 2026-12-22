"""The overrides file that sets aside what is not data."""

from __future__ import annotations

from pathlib import Path

import pytest

from idleonwikibot.core.coverage.not_data import NOT_DATA, listed
from idleonwikibot.core.coverage.not_yet_read import NotYetRead, load, write


def test_a_section_is_set_aside_by_name_or_pattern() -> None:
    found = listed()
    assert found.section("ItemNamesLANG")
    assert found.section("NPCdialogueKorea")
    assert not found.section("ItemRepo")


def test_a_code_entry_is_set_aside_by_kind_and_the_start_of_its_sample() -> None:
    found = listed()
    sample = '"Samurai_Guardian"==this._DT?this._DT="Samurai":"Biggole_Mole"==this._DT'
    assert found.entry("chain", sample)
    assert not found.entry("packed", sample)
    assert not found.entry("chain", "0==t?2:1==t?4")


def test_every_entry_of_the_file_has_its_reason() -> None:
    found = listed()
    assert found.sections and found.code
    assert all(why for _pattern, why in found.sections)
    assert all(why for _kind, _prefix, why in found.code)


def test_an_entry_without_a_reason_is_refused(tmp_path: Path) -> None:
    path = tmp_path / "not_data.toml"
    path.write_text('[[sections]]\nmatch = "X*"\n', encoding="utf-8")
    with pytest.raises(ValueError, match="reason"):
        listed(path)
    assert NOT_DATA.is_file()


def test_the_count_survives_the_saved_file(tmp_path: Path) -> None:
    path = write(NotYetRead(label="1.22", previous=None, not_data=24), tmp_path)
    assert load("1.22", tmp_path).not_data == 24
    path.write_text(path.read_text(encoding="utf-8").replace('"not_data": 24', '"positions": 0'), encoding="utf-8")
    assert load("1.22", tmp_path).not_data == 0
