"""A full run's failures are held against `tests/KNOWN_FAILURES.md`."""

from __future__ import annotations

from pathlib import Path

import pytest

from idleonwikibot.core.tools.checks import known_failures

pytestmark = pytest.mark.guard

REPORT = """<testsuites><testsuite>
<testcase classname="tests.test_a" name="test_x"><failure message="boom"/></testcase>
<testcase classname="tests.test_a" name="test_ok"/>
<testcase classname="tests.test_b" name="test_y"><error message="no data"/></testcase>
</testsuite></testsuites>"""
LIST = """| Tests | Count | Cause | Fixed by |
| --- | ---: | --- | --- |
| `test_a.py` (two cases) | 4 | c | T |
"""


def test_a_failure_in_an_unnamed_file_is_new(tmp_path: Path) -> None:
    report, listing = tmp_path / "r.xml", tmp_path / "K.md"
    report.write_text(REPORT, encoding="utf-8")
    listing.write_text(LIST, encoding="utf-8")
    assert known_failures.unlisted(report, listing) == [("test_b.py::test_y", "no data")]
    assert known_failures.listed_count(listing) == 4


def test_nothing_is_new_when_every_file_is_named(tmp_path: Path) -> None:
    report, listing = tmp_path / "r.xml", tmp_path / "K.md"
    report.write_text("<testsuites><testsuite/></testsuites>", encoding="utf-8")
    listing.write_text(LIST, encoding="utf-8")
    assert known_failures.unlisted(report, listing) == []
