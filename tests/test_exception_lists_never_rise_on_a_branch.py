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


def _renamed(base: str) -> dict[str, str]:
    """Each file the branch moved since ``base``, its path now to its path there, with and without the
    package folder, as the lists name files either way."""
    out: dict[str, str] = {}
    for line in (_git("diff", "--name-status", "-M", base, "--", "idleonwikibot") or "").splitlines():
        status, *paths = line.split("	")
        if status.startswith("R") and len(paths) == 2:
            old, new = paths
            out[new] = old
            out[new.removeprefix("idleonwikibot/")] = old.removeprefix("idleonwikibot/")
    return out


def _before(key: str, before: dict[str, int], renamed: dict[str, str]) -> int:
    """``key``'s count at the base, a moved file's under the path it had there."""
    if key in before:
        return before[key]
    moved = next((key.replace(new, old, 1) for new, old in sorted(renamed.items(), key=lambda one: -len(one[0]))
                  if new in key), None)
    return before.get(moved, 0) if moved is not None else 0


def test_no_branch_raises_an_exception_list() -> None:
    merging = (_git("rev-parse", "-q", "--verify", "MERGE_HEAD") or "").strip()
    # A merge in progress is held to what it merges in: the base the branch has once it is committed.
    base = (_git("merge-base", merging or "HEAD", "main") or "").strip()
    head = (_git("rev-parse", "HEAD") or "").strip()
    if not base or base == head:
        pytest.skip("on main: nothing to compare")
    renamed = _renamed(base)
    risen: list[str] = []
    for file in sorted(TESTS.glob("*_cases.toml")):
        before_text = _git("show", f"{base}:tests/{file.name}")
        if before_text is None:
            continue
        before = _counts(before_text)
        if merging:
            # Either side's count holds: the branch's list as it stood, main's as it comes in.
            held = _counts(_git("show", f"HEAD:tests/{file.name}") or "")
            before = {key: max(before.get(key, 0), held.get(key, 0)) for key in before.keys() | held.keys()}
        # A top table the base lacks is a check the branch adds: its list starts with what the code holds.
        checks = set(tomllib.loads(before_text))
        now = tomllib.loads(file.read_text(encoding="utf-8"))
        for key, count in _counts(file.read_text(encoding="utf-8")).items():
            table = next((one for one in now if key == one or key.startswith(f"{one}.")), "")
            if table and table not in checks and not file.name.startswith("any_type"):
                continue
            if count > (was := _before(key, before, renamed)):
                risen.append(f"{file.name}: {key} {was} -> {count}")
    assert not risen, (
        "an exception list only falls; write the new code in the shape its check names instead:\n"
        + "\n".join(risen))
