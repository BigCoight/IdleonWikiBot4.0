"""What an older build's output keeps: no TypeScript, no search index, its JSON compacted.

The newest build alone carries ``ts/`` and ``find.sqlite`` (``export`` writes them for
it only) and plain JSON; every other build's export folder and every re-derived cache
entry drops the first two, and every other build in the shared folder keeps its
sections and its export's rows and rules gzipped (:mod:`generated_files`). Named here
by that rule and removed a file at a time, never by a sweep of the folders that hold
them. ``update`` retires the build a new one replaces once ``latest/`` takes the new one
(:func:`latest.retire_replaced`); ``core/tools/older_builds.py`` lists and applies the rule.
"""

from __future__ import annotations

from pathlib import Path

from idleonwikibot.core.export.find_index import INDEX_FILE
from idleonwikibot.core.store import generated_files
from idleonwikibot.core.store.rederived_cache import (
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


def uncompacted(sections_root: Path, exported_root: Path, newest: str | None) -> list[Path]:
    """The plain JSON :func:`generated_files.compactable` names in every build but the newest."""
    labels = {one.name for root in (sections_root, exported_root) if root.is_dir() for one in root.iterdir() if one.is_dir()}
    return [
        one
        for label in sorted(labels - NOT_BUILDS - ({newest} if newest else set()))
        for one in generated_files.compactable(sections_root / label, exported_root / label)
    ]


def compact(found: list[Path]) -> int:
    """Compact what :func:`uncompacted` named; the bytes saved."""
    return sum(generated_files.compact(one) for one in found)


def retire(label: str, sections_root: Path, exported_root: Path) -> str:
    """Make `label`, no longer the newest build, what an older build keeps."""
    export = exported_root / label
    removed = remove([one for one in (export / TYPESCRIPT, export / INDEX_FILE) if one.exists()])
    saved = compact(generated_files.compactable(sections_root / label, export))
    return f"{label}: {removed.render()}, compacting saved {saved:,} bytes"
