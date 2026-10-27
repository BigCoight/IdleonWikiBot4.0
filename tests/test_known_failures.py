"""`tests/KNOWN_FAILURES.md` is written from a JUnit report and only loses rows."""

from __future__ import annotations

from pathlib import Path

import pytest

from idleonwikibot.core.tools.checks import known_failures

pytestmark = pytest.mark.guard

REPORT = """<testsuites><testsuite>
<testcase classname="tests.test_a" name="test_x"><failure message="boom\nmore"/></testcase>
<testcase classname="tests.test_a" name="test_ok"/>
<testcase classname="tests.test_b" name="test_y"><error message="no data"/></testcase>
</testsuite></testsuites>"""


def test_a_new_failure_is_unassigned_and_a_cause_is_kept(tmp_path: Path) -> None:
    report, out = tmp_path / "r.xml", tmp_path / "K.md"
    report.write_text(REPORT, encoding="utf-8")
    assert known_failures.write(report, out) == 2
    out.write_text(out.read_text(encoding="utf-8").replace("| boom more | unassigned", "| the cause | T1"), encoding="utf-8")
    known_failures.write(report, out)
    text = out.read_text(encoding="utf-8")
    assert "| `tests/test_a::test_x` | the cause | T1 |" in text
    assert "| `tests/test_b::test_y` | no data | unassigned |" in text


def test_a_passing_test_leaves_the_list(tmp_path: Path) -> None:
    report, out = tmp_path / "r.xml", tmp_path / "K.md"
    report.write_text(REPORT, encoding="utf-8")
    known_failures.write(report, out)
    report.write_text("<testsuites><testsuite/></testsuites>", encoding="utf-8")
    assert known_failures.write(report, out) == 0
