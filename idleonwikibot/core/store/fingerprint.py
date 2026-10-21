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
from pathlib import Path
from typing import Any

from idleonwikibot import paths

#: Folders of the package that no build step imports: the wiki client, the app,
#: the command line and the subject modules. Editing them leaves the data alone.
NOT_AN_INPUT = ("core/cli", "core/app", "core/wiki", "core/server", "subjects")

_files: dict[tuple[str, int, int], str] = {}
_code: dict[Path, str] = {}


def digest_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def digest_text(*parts: str) -> str:
    """One digest of several strings, kept apart so ``("ab", "c")`` differs from ``("a", "bc")``."""
    whole = hashlib.sha256()
    for part in parts:
        whole.update(part.encode("utf-8"))
        whole.update(b"\0")
    return whole.hexdigest()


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


def code_digest(root: Path | None = None) -> str:
    """The digest of every file of the package a build step can import."""
    base = root or paths.PACKAGE_ROOT
    if base not in _code:
        whole = hashlib.sha256()
        for folder, folders, names in os.walk(base):
            folders[:] = sorted(one for one in folders if one != "__pycache__")
            here = Path(folder).relative_to(base).as_posix()
            if any(here == skip or here.startswith(f"{skip}/") for skip in NOT_AN_INPUT):
                folders[:] = []
                continue
            for name in sorted(names):
                whole.update(f"{here}/{name}".encode())
                whole.update(digest_file(Path(folder) / name).encode())
        _code[base] = whole.hexdigest()
    return _code[base]
