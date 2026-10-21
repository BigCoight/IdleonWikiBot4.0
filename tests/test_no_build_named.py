"""No test reads a real build by its number: values come from a cut, invariants from the newest build.

A label as made-up data (a temporary archive's "1.22") is allowed; a read of
the extracted or exported build, the installed bundle's annotations or a
``Version`` by number is not. The files that still do are listed in
``build_readers.txt``, and the list only shrinks.
"""

from __future__ import annotations

import re
from pathlib import Path

TESTS = Path(__file__).resolve().parent
READ = re.compile(
    r"""(extracted|exported)\(\s*["']1\.\d\d|Version\(\s*["']1\.\d\d|for_version\(\s*["']1\.\d\d"""
    r"""|(SECTIONS_ROOT|EXPORTED_ROOT)\s*/\s*["']1\.\d\d|Decipherer\(\s*["']1\.\d\d|load_version\(\s*["']1\.\d\d"""
)
LISTED = {
    line for line in (TESTS / "build_readers.txt").read_text(encoding="utf-8").splitlines()
    if line and not line.startswith("#")
}


def _reading() -> set[str]:
    return {path.name for path in TESTS.glob("*.py") if READ.search(path.read_text(encoding="utf-8"))}


def test_no_new_test_reads_a_build_by_number() -> None:
    assert sorted(_reading() - LISTED) == []


def test_a_file_that_stopped_reading_a_build_by_number_leaves_the_list() -> None:
    assert sorted(LISTED - _reading()) == []
