"""Content fingerprints: what a step read, reduced to a string that changes when it does.

A step whose fingerprint matches the one it was stored under last build gives the
same output, so its stored output is reused instead of rebuilt. **A fingerprint
names its inputs by content, never by time or by path**: a file touched and not
changed is the same input, and a file changed and given back its old mtime is not.

The code is an input. :func:`code_digest` covers every source file the build
steps import, so a change to a repository, a model or the evaluator rebuilds
every step; only a build whose data changed and whose code did not is reused.
"""

from __future__ import annotations

import hashlib
import json
import os
from collections.abc import Iterable
from contextlib import suppress
from pathlib import Path
from typing import Any

from idleonwikibot import paths
from idleonwikibot.overrides.constants import bot_parameter

#: Folders of the package that no build step imports: the wiki client, the app,
#: the command line and the subject modules. Editing them leaves the data alone.
NOT_AN_INPUT = ("core/cli", "core/app", "core/wiki", "core/server", "subjects")

#: Files that order the build steps and build nothing: the update's step list
#: and the engine running it. Editing them leaves every step's output alone.
NOT_AN_INPUT_FILES = ("core/store/update.py", "core/store/steps.py")

#: How much of a digest names a kept file.
SHORT = bot_parameter(20, why="short enough for a deep path, long enough that no two inputs share one")

_files: dict[tuple[str, int, int], str] = {}
_code: dict[tuple[Path, tuple[str, ...]], str] = {}


def digest_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def digest_text(*parts: str) -> str:
    """One digest of several strings, kept apart so ``("ab", "c")`` differs from ``("a", "bc")``."""
    whole = hashlib.sha256()
    for part in parts:
        whole.update(part.encode("utf-8"))
        whole.update(b"\0")
    return whole.hexdigest()


def newest_first(paths: Iterable[Path]) -> list[Path]:
    """Files or folders by when they were last written or used, the latest first."""
    return sorted(paths, key=_written, reverse=True)


def place_kept(partial: Path, path: Path) -> None:
    """Move a finished copy to where it is kept.

    A file another process has open cannot be replaced on Windows. A kept file is named by the key of what it
    holds, so the one there is as good: the copy is dropped, and the work that made it goes on.
    """
    try:
        os.replace(partial, path)
    except PermissionError:
        with suppress(PermissionError):
            partial.unlink(missing_ok=True)


def drop_past(paths: Iterable[Path], keep: int) -> None:
    """Remove all but the ``keep`` files last used; one another process has open is left for the next time."""
    for old in newest_first(paths)[keep:]:
        with suppress(PermissionError):
            old.unlink(missing_ok=True)


def _written(path: Path) -> int:
    try:
        return path.stat().st_mtime_ns
    except FileNotFoundError:
        # Another process dropped it between the listing and here: there is nothing to keep.
        return 0


def short_key(*parts: str) -> str:
    """:func:`digest_text`, cut to a file name's length."""
    return digest_text(*parts)[:SHORT]


def digest_json(value: Any) -> str:
    return digest_bytes(
        json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()
    )


def digest_file(path: Path) -> str:
    """The digest of a file's bytes, or ``"absent"``; read once per size and mtime."""
    try:
        stat = path.stat()
    except OSError:
        return "absent"
    key = (str(path), stat.st_size, stat.st_mtime_ns)
    if key not in _files:
        _files[key] = digest_bytes(path.read_bytes())
    return _files[key]


def code_digest(root: Path | None = None, only: tuple[str, ...] = ()) -> str:
    """The digest of every file of the package a build step can import.

    Args:
        root: The package; the installed one by default.
        only: Folders or files of the package, relative to it, to cover instead
            (``("core/extract", "facts")``; ``(".",)`` is the whole package, the
            command line and the wiki code included). A step that imports only
            those is rebuilt only when one of them changes.
    """
    base = root or paths.PACKAGE_ROOT
    key = (base, only)
    if key not in _code:
        whole = hashlib.sha256()
        for folder, folders, names in os.walk(base):
            folders[:] = sorted(one for one in folders if one != "__pycache__")
            here = Path(folder).relative_to(base).as_posix()
            if not only and any(here == skip or here.startswith(f"{skip}/") for skip in NOT_AN_INPUT):
                folders[:] = []
                continue
            for name in sorted(names):
                relative = f"{here}/{name}"
                if only and not any(_under(relative, one) for one in only):
                    continue
                if not only and relative.removeprefix("./") in NOT_AN_INPUT_FILES:
                    continue
                whole.update(relative.encode())
                whole.update(digest_file(Path(folder) / name).encode())
        _code[key] = whole.hexdigest()
    return _code[key]


def _under(relative: str, scope: str) -> bool:
    """Whether a walked file (``./core/x.py`` or ``core/x.py``) lies in ``scope``."""
    path = relative.removeprefix("./")
    return scope == "." or path == scope or path.startswith(f"{scope}/")
