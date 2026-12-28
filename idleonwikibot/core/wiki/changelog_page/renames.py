"""A rename said once: on the thing renamed, never again on the rows that name it."""

from __future__ import annotations

from collections.abc import Sequence

from idleonwikibot.core.wiki.history.shapes import Entry, objects, text

#: The labels of a row's own name, and what a change of it is called.
_NAMES, RENAMED = frozenset({"Name", "Display name"}), "Renamed"


def _pair(field: Entry) -> tuple[str, str]:
    return text(field, "before"), text(field, "after")


def _kept(fields: Sequence[Entry], renames: frozenset[tuple[str, str]]) -> list[Entry]:
    out: list[Entry] = []
    for one in fields:
        if "inside" in one:
            if inside := _kept(objects(one["inside"]), renames):
                out.append({**one, "inside": list(inside)})
        elif _pair(one) not in renames:
            out.append(one)
        elif text(one, "label") in _NAMES:
            out.append({**one, "label": RENAMED})
    return out


def renames_once(rows: Sequence[Entry]) -> list[Entry]:
    """A table's changed rows with each rename said on the thing renamed, as :data:`RENAMED`.

    A row that only names that thing (what it needs) did not change: the field is left out, and the row where
    it holds nothing else. A row whose other values changed too is another thing in the same place, not a rename.
    """
    alone = [fields[0] for row in rows if len(fields := objects(row.get("fields"))) == 1]
    renames = frozenset(_pair(field) for field in alone if text(field, "label") in _NAMES and all(_pair(field)))
    if not renames:
        return list(rows)
    return [{**row, "fields": list(fields)} for row in rows if (fields := _kept(objects(row.get("fields")), renames))]
