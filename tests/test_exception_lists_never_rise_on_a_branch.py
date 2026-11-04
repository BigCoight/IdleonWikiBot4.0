"""A branch never raises an exception list: every count in ``tests/*_cases.toml`` is at most its
merge-base with main's, and no entry is new.

The lists hold what the code did before a rule became a check; they only fall. A count that rises
is new code written the old way, and it is rewritten in the shape, not listed. On main itself
(nothing to compare) the check passes.
"""

from __future__ import annotations

import subprocess
import tomllib
from pathlib import Path
from typing import cast

import pytest

pytestmark = pytest.mark.guard

TESTS = Path(__file__).parent
ROOT = TESTS.parent


def _git(*args: str) -> str | None:
    done = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
    return done.stdout if done.returncode == 0 else None


def _counts(text: str) -> dict[str, int]:
    """Every numeric leaf of a cases file, by its dotted path."""
    out: dict[str, int] = {}

    def walk(at: str, value: object) -> None:
        if isinstance(value, dict):
            for key, inner in cast(dict[str, object], value).items():
                walk(f"{at}.{key}" if at else key, inner)
        elif isinstance(value, int) and not isinstance(value, bool):
            out[at] = value

    parsed: object = tomllib.loads(text)
    walk("", parsed)
    return out


def test_no_branch_raises_an_exception_list() -> None:
    base = (_git("merge-base", "HEAD", "main") or "").strip()
    head = (_git("rev-parse", "HEAD") or "").strip()
    if not base or base == head:
        pytest.skip("on main: nothing to compare")
    risen: list[str] = []
    for file in sorted(TESTS.glob("*_cases.toml")):
        before_text = _git("show", f"{base}:tests/{file.name}")
        if before_text is None:
            continue
        before = _counts(before_text)
        for key, count in _counts(file.read_text(encoding="utf-8")).items():
            if count > before.get(key, 0):
                risen.append(f"{file.name}: {key} {before.get(key, 0)} -> {count}")
    assert not risen, (
        "an exception list only falls; write the new code in the shape its check names instead:\n"
        + "\n".join(risen))
