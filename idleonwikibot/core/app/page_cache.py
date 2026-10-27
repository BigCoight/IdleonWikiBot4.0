"""Pages too slow to build inside a request: built once by a job, then read from disk.

A request never computes one. It asks :func:`load`; on a miss the page shows a
job's progress instead, and the job -- the ``changelog`` command with
``--app-cache`` -- builds the value and :func:`store` keeps it. Later requests
read it back in well under a second.

**A value is keyed by everything that can change it**: the two captures' bundle
hashes, the comparison's mode, and this code's format and renderer versions. A
patch to either capture, or a release that moves either version, is a new key,
so a stale page is never read; the old file is simply not asked for again.

The files are pickles of this project's own objects, written and read by this
checkout only, under ``generated/cache/app-pages/`` -- which, like all of
``generated/``, can be deleted at any moment.
"""

from __future__ import annotations

import os
import pickle
import re
from pathlib import Path
from typing import Any

from idleonwikibot.core.store.release import format_version, renderer_version
from idleonwikibot.paths import CACHE_ROOT

#: Where the built pages are kept.
PAGES_ROOT = CACHE_ROOT / "app-pages"


def key(kind: str, old_sha: str, new_sha: str, mode: str) -> str:
    """The file name of one pair's page of ``kind``."""
    slug = re.sub(r"[^a-z0-9]+", "-", mode.lower()).strip("-")[:24]
    return (
        f"{kind}-{old_sha[:12]}-{new_sha[:12]}-{slug}"
        f"-f{format_version()}-r{renderer_version()}.pickle"
    )


def load(name: str, root: Path | None = None) -> Any | None:
    """The kept value, or None when it was never built or names a class the code no longer has."""
    path = (root or PAGES_ROOT) / name
    if not path.is_file():
        return None
    with path.open("rb") as held:
        try:
            return pickle.load(held)  # noqa: S301 -- written by this checkout's own job
        except (AttributeError, ModuleNotFoundError, pickle.UnpicklingError):
            # A class moved or renamed since the page was kept: the page is built again.
            return None


def store(name: str, value: Any, root: Path | None = None) -> Path:
    """Keep ``value``; written beside its place and moved in, so a reader never sees half."""
    root = root or PAGES_ROOT
    root.mkdir(parents=True, exist_ok=True)
    path = root / name
    partial = path.with_suffix(f".{os.getpid()}.partial")
    with partial.open("wb") as out:
        pickle.dump(value, out, protocol=pickle.HIGHEST_PROTOCOL)
    partial.replace(path)
    return path


__all__ = ["PAGES_ROOT", "key", "load", "store"]
