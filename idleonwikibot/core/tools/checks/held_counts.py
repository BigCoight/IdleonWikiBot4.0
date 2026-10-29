"""A checker's errors held per file and per kind against a list that only falls.

`any_types` (mypy with ``Any`` refused) and `pyright_types` (strict basedpyright) each count
their errors by (file, kind); this holds those counts against their cases file, so one kind
cannot pay for another and a file not listed holds none.
"""

from __future__ import annotations

import sys
import tomllib
from collections import Counter
from collections.abc import Callable
from pathlib import Path

#: A checker: the files to check, and its errors counted by (file, kind).
Count = Callable[[list[str]], Counter[tuple[str, str]]]


def listed(cases: Path) -> dict[str, dict[str, int]]:
    """Per file, per kind: the counts a cases file holds."""
    held: dict[str, dict[str, int]] = tomllib.loads(cases.read_text(encoding="utf-8"))
    return held


def risen(found: Counter[tuple[str, str]], cases: Path) -> list[str]:
    """Each file and kind whose count passed what ``cases`` lists, with both numbers."""
    allowed = listed(cases)
    return [f"{path} [{kind}]: {count} (listed {allowed.get(path, {}).get(kind, 0)})"
            for (path, kind), count in sorted(found.items()) if count > allowed.get(path, {}).get(kind, 0)]


def run(count: Count, cases: Path, said: str) -> int:
    """Check the files named on the command line, or the whole package; print what rose."""
    wrong = risen(count(sys.argv[1:] or ["idleonwikibot"]), cases)
    for line in wrong:
        print(f"{said}: {line}", file=sys.stderr)
    return 1 if wrong else 0
