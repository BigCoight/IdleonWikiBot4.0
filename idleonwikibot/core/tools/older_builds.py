"""What an older build's output no longer keeps: its TypeScript and its search index.

The newest build alone carries ``ts/`` and ``find.sqlite`` (``export`` writes them for
it only); every other build's export folder and every re-derived cache entry drops
them. Named here by that rule and removed a file at a time, never by a sweep of the
folders that hold them.

    python -m idleonwikibot.core.tools.older_builds            # list what would go
    python -m idleonwikibot.core.tools.older_builds --remove   # remove it
"""

from __future__ import annotations

import sys
from pathlib import Path

from idleonwikibot import paths
from idleonwikibot.core.export.find_index import INDEX_FILE
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.rederived_cache import (
    REDERIVED,
    Removed,
    is_entry,
    remove_entry,
)

#: The folder of TypeScript an export writes beside ``repo/``.
TYPESCRIPT = "ts"

#: Folders under the exported root that are not one build's export.
NOT_BUILDS = frozenset({"latest", "history"})


def exports_of(exported_root: Path, rederived: Path) -> list[Path]:
    """Every build export folder: one per label under ``exported_root``, and each re-derived entry's."""
    own = [one for one in sorted(exported_root.iterdir()) if one.is_dir() and one.name not in NOT_BUILDS] \
        if exported_root.is_dir() else []
    cached = [one / "exported" / one.name for one in sorted(rederived.iterdir()) if is_entry(one)] \
        if rederived.is_dir() else []
    return own + [one for one in cached if one.is_dir()]


def dropped(exported_root: Path, rederived: Path, newest: str | None) -> list[Path]:
    """The ``ts/`` folders and ``find.sqlite`` files of every build export but the newest's own."""
    found: list[Path] = []
    for export in exports_of(exported_root, rederived):
        if export.parent == exported_root and export.name == newest:
            continue
        found += [one for one in (export / TYPESCRIPT, export / INDEX_FILE) if one.exists()]
    return found


def remove(found: list[Path]) -> Removed:
    """Remove what :func:`dropped` named: a folder a file at a time, a file by itself."""
    total = Removed(entries=[], files=0, bytes=0)
    for one in found:
        if one.is_dir():
            total += remove_entry(one)
        else:
            size = one.stat().st_size
            one.unlink()
            total += Removed(entries=[one.name], files=1, bytes=size)
    return total


def main(argv: list[str]) -> int:
    entries = Archive().in_build_order()
    newest = entries[-1].label if entries else None
    found = dropped(paths.SHARED_GENERATED_ROOT / paths.EXPORTED_ROOT.name, REDERIVED, newest)
    if argv == ["--remove"]:
        print(remove(found).render())
        return 0
    if argv:
        print("usage: older_builds [--remove]", file=sys.stderr)
        return 2
    print("\n".join(str(one) for one in found) or "nothing to remove")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
