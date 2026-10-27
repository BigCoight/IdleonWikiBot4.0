"""Runs of builds whose record in a history file reads the same."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from idleonwikibot.core.store import history
from idleonwikibot.core.store.published import pacific_day
from idleonwikibot.repos._core.base import Repository


def stored(repo: Repository[Any], subject: tuple[str, str], root: Path, own: Any) -> list[tuple[str, str | None, Any]]:
    """(build, published day on US Pacific time, value) per build of ``subject``'s history before
    ``repo``'s build, oldest first, then its own build's ``own`` value."""
    sha256 = str(repo.version.manifest().get("sha256") or "")
    found: list[tuple[str, str | None, Any]] = []
    for one in history.read(root / subject[0]):
        if one["sha256"] == sha256:
            break
        stamp = one.get("published")
        found.append((str(one["build"]), pacific_day(stamp), one[subject[1]]))
    found.append((repo.version.version, found_day(repo, root, subject, sha256), own))
    return found


def found_day(repo: Repository[Any], root: Path, subject: tuple[str, str], sha256: str) -> str | None:
    """The day ``repo``'s own build was published, where its history record says."""
    for one in history.read(root / subject[0]):
        if one["sha256"] == sha256 and one.get("published"):
            return pacific_day(str(one["published"]))
    return None


def runs(builds: list[tuple[str, str | None, Any]]) -> list[tuple[str, str, str | None, Any]]:
    """(first, last, first's day, value) per run of builds whose value is equal."""
    out: list[tuple[str, str, str | None, Any]] = []
    for build, day, value in builds:
        if out and out[-1][3] == value:
            out[-1] = (out[-1][0], build, out[-1][2], value)
        else:
            out.append((build, build, day, value))
    return out
