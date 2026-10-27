"""A full run's failures held against ``tests/KNOWN_FAILURES.md``.

The list is kept by hand, grouped by cause with the task that fixes each group; its
first column names test files (with a case or a note). A failed test whose file
is named nowhere in that column is new on ``main``: it is fixed the same day or
becomes the next task. :func:`unlisted` finds them from a JUnit report.
"""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from pathlib import Path

from idleonwikibot.overrides.constants import bot_parameter

MESSAGE_CHARS = bot_parameter(120, why="a failure line stays on one screen line")


def failed(report: Path) -> list[tuple[str, str]]:
    """Each failed or errored test as ``(file::test, first line of its message)``."""
    out: list[tuple[str, str]] = []
    for case in ET.parse(report).getroot().iter("testcase"):
        bad = case.find("failure")
        if bad is None:
            bad = case.find("error")
        if bad is not None:
            module = case.get("classname", "").split(".")[1:2] or [""]
            name = f"{module[0]}.py::{case.get('name', '')}"
            message = (bad.get("message") or "").splitlines()
            out.append((name, message[0][:MESSAGE_CHARS] if message else ""))
    return sorted(out)


def listed_files(path: Path) -> set[str]:
    """The test files the list's rows name."""
    text = path.read_text(encoding="utf-8") if path.is_file() else ""
    return {m for line in text.splitlines() if line.startswith("| `") for m in re.findall(r"test_\w+\.py", line.split("|")[1])}


def listed_count(path: Path) -> int:
    """The failures the list counts: the sum of its Count column."""
    text = path.read_text(encoding="utf-8") if path.is_file() else ""
    return sum(int(m.group(1)) for line in text.splitlines() if (m := re.match(r"\| `[^|]*\| (\d+) \|", line)))


def unlisted(report: Path, path: Path) -> list[tuple[str, str]]:
    files = listed_files(path)
    return [(name, message) for name, message in failed(report) if name.split("::")[0] not in files]
