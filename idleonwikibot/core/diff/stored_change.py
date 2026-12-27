"""A build pair's stored change, read: the comparison ``wiki-changes`` saved once per pair.

``core/wiki/changelog_store.py`` writes and draws them; any layer reads one here, by the two
builds' labels: the changelog, and a View reading a field's earlier values.
"""

from __future__ import annotations

import json
from collections.abc import Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from idleonwikibot.core.diff.data import (
    MISSING,
    ExportDiff,
    FieldChange,
    RepoDiff,
    RowChange,
)
from idleonwikibot.core.store import generated_files
from idleonwikibot.models._core.exported_data import ExportedRow
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.read_inputs import note_file, note_listing, note_part
from idleonwikibot.repos._core.reads import recording

FORMAT = bot_parameter(1, why="the stored change's own layout; a file written at another is compared again")

#: How a field one side lacks is written, since JSON has no absent value.
ABSENT = {"$missing": True}


def root_of(exported_root: Path) -> Path:
    """Where the stored changes live: beside the exported builds, never inside one."""
    return exported_root.parent / "history" / "changes"


def file_name(old: str, new: str) -> str:
    return f"{old}__{new}.json"


@dataclass
class Stored:
    """One build pair's comparison, as drawing needs it and nothing more."""

    old: str
    new: str
    mode: str
    #: The code digest of the run that compared the pair.
    code: str
    diff: ExportDiff
    #: Each repository's row count on each build, by class name.
    rows_before: dict[str, int]
    rows_after: dict[str, int] = field(default_factory=dict)
    #: Each build's recorded problems by repository; ``None`` where it kept none.
    problems_before: dict[str, list[str]] | None = None
    problems_after: dict[str, list[str]] | None = None
    #: The code facts the older build failed to read whose anchors its code lacks.
    absent_before: list[str] = field(default_factory=list)
    #: The repositories new to this pair whose data the older build's bundle already held; ``None``
    #: where no bundle has been asked.
    existed_before: dict[str, list[str]] | None = None
    #: Every name the drawing looked up in the newer build (``item:<id>`` ...).
    names: dict[str, str] = field(default_factory=dict)
    #: The newer build's rows a ``name`` rule read: ``Folder/Repo -> key -> row``.
    rows: dict[str, dict[str, ExportedRow]] = field(default_factory=dict)
    #: By repository, the digest of its rows on both builds and of the code it was compared with
    #: (:mod:`core.diff.fingerprints`); empty where the pair recorded none.
    rows_digests: dict[str, str] = field(default_factory=dict[str, str])
    code_digests: dict[str, str] = field(default_factory=dict[str, str])
    format: int = FORMAT


def read_value(value: Any) -> Any:
    return MISSING if value == ABSENT else value


def from_json(payload: Mapping[str, Any]) -> Stored:
    repos = [
        RepoDiff(
            name=name,
            category=one["category"],
            added=list(one["added"]),
            removed=list(one["removed"]),
            changed=[
                RowChange(key, tuple(FieldChange(f, read_value(b), read_value(a)) for f, b, a in fields))
                for key, fields in one["changed"]
            ],
            unchanged=one["unchanged"],
            only_in=one["only_in"],
            rows=dict(one["rows"]),
            order=list(one["order"]),
        )
        for name, one in payload["repos"].items()
    ]
    old, new = str(payload["old"]), str(payload["new"])
    return Stored(
        old=old,
        new=new,
        mode=payload["mode"],
        code=payload["code"],
        diff=ExportDiff(old, new, repos),
        rows_before=dict(payload["rows_before"]),
        rows_after=dict(payload["rows_after"]),
        problems_before=payload["problems_before"],
        problems_after=payload["problems_after"],
        absent_before=list(payload["absent_before"]),
        existed_before=None if (held := payload.get("held_before")) is None else {key: list(rows) for key, rows in held.items()},
        names=dict(payload["names"]),
        rows={key: dict(rows) for key, rows in payload["rows"].items()},
        rows_digests=dict(payload.get("rows_digests", {})),
        code_digests=dict(payload.get("code_digests", {})),
        format=payload["format"],
    )


def load_repository(root: Path, old: str, new: str, name: str) -> RepoDiff | None:
    """One repository's part of the pair's stored change, empty where it has none; ``None`` where no change is stored.

    Only that part counts as read: the file also says which code compared the pair, and what else changed.
    """
    note_part(root / file_name(old, new), "repos", name)
    with recording(None):
        stored = load(root, old, new)
    if stored is None:
        return None
    return next((one for one in stored.diff.repos if one.name == name), RepoDiff(name, ""))


def stored_before(root: Path, new: str) -> str | None:
    """The build whose stored change ends at ``new``: none where no stored change does, or more than one."""
    note_listing(root, file_name("*", new))
    found = [one for one in generated_files.json_files(root) if one.match(file_name("*", new))]
    return found[0].name.removesuffix(file_name("", new)) if len(found) == 1 else None


def load(root: Path, old: str, new: str) -> Stored | None:
    """The pair's stored change, or ``None`` where none is stored."""
    path = root / file_name(old, new)
    note_file(path)
    if not generated_files.exists(path):
        return None
    from idleonwikibot.core.diff.stored_names import under_current_names

    return under_current_names(from_json(json.loads(generated_files.read_text(path))))
