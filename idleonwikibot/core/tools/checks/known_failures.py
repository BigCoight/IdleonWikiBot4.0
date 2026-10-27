"""``tests/KNOWN_FAILURES.md``, written from one full run's JUnit report.

A test that fails on ``main`` is listed with its cause and the task that fixes it.
The cause and task of a row already in the file are kept; a new failure is written
with the first line of its message and ``unassigned``, and is fixed the same day or
becomes the next task. A row whose test passed leaves the list.
"""

from __future__ import annotations

import xml.etree.ElementTree as ET
from pathlib import Path

HEADER = """# Known failures on main

Written by `python -m idleonwikibot known-failures <junit.xml>` from one full run
(`pytest -q --junitxml=<junit.xml>`). A test listed here is not re-run on `main` by
a worker to compare. The list only shrinks: a new failure is fixed the same day or
becomes the next task.

| Test | Cause | Fixed by |
| --- | --- | --- |
"""
UNASSIGNED = "unassigned"


def failed(report: Path) -> list[tuple[str, str]]:
    """Each failed or errored test as ``(id, first line of its message)``."""
    out: list[tuple[str, str]] = []
    for case in ET.parse(report).getroot().iter("testcase"):
        bad = case.find("failure")
        if bad is None:
            bad = case.find("error")
        if bad is not None:
            name = f"{case.get('classname', '').replace('.', '/')}::{case.get('name', '')}"
            out.append((name, (bad.get("message") or "").splitlines()[0][:120] if bad.get("message") else ""))
    return sorted(out)


def previous(path: Path) -> dict[str, tuple[str, str]]:
    kept: dict[str, tuple[str, str]] = {}
    if path.is_file():
        for line in path.read_text(encoding="utf-8").splitlines():
            cells = [c.strip() for c in line.strip("|").split("|")]
            if line.startswith("| `") and len(cells) == 3:
                kept[cells[0].strip("`")] = (cells[1], cells[2])
    return kept


def write(report: Path, path: Path) -> int:
    kept = previous(path)
    rows = []
    for name, message in failed(report):
        cause, task = kept.get(name, (message.replace("|", "/") or UNASSIGNED, UNASSIGNED))
        rows.append(f"| `{name}` | {cause} | {task} |")
    path.write_text(HEADER + "\n".join(rows) + ("\n" if rows else ""), encoding="utf-8")
    return len(rows)
