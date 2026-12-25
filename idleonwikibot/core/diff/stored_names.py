"""A stored comparison under today's repository and field names (``overrides/names/renamed.toml``)."""

from __future__ import annotations

import json
from collections import Counter
from collections.abc import Mapping
from dataclasses import replace

from idleonwikibot.core.diff.data import (
    MISSING,
    FieldChange,
    RepoDiff,
    RowChange,
    missing,
)
from idleonwikibot.core.diff.stored_change import Stored
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.places import folder_by_name
from idleonwikibot.repos._core.renamed import (
    current_key,
    current_values,
    stored_repositories,
)


def under_current_names(stored: Stored) -> Stored:
    """The stored change with every repository and field under today's names.

    A pair is compared once, so a class or a field renamed since is still under its old name in the
    file. Rows of an old name whose current one the pair also holds are said there, and go.
    """
    olds = stored_repositories()

    def renamed[T](held: Mapping[str, T]) -> dict[str, T]:
        out = {name: value for name, value in held.items() if name not in olds}
        for name, value in held.items():
            if name in olds:
                out.setdefault(olds[name], value)
        return out

    repos = renamed({one.name: one for one in stored.diff.repos})
    rows = renamed({key.rpartition("/")[2]: one for key, one in stored.rows.items()})
    return replace(
        stored,
        diff=replace(stored.diff, repos=[renamed_rows(_current(name, one)) for name, one in repos.items()]),
        rows_before=renamed(stored.rows_before),
        rows_after=renamed(stored.rows_after),
        problems_before=None if stored.problems_before is None else renamed(stored.problems_before),
        problems_after=None if stored.problems_after is None else renamed(stored.problems_after),
        rows_digests=renamed(stored.rows_digests),
        code_digests=renamed(stored.code_digests),
        rows={current_key(name): {key: current_values(row, row, name) for key, row in held.items()}
              for name, held in rows.items()},
    )


def _current(name: str, repo: RepoDiff) -> RepoDiff:
    """One repository's part of a stored change as ``name``, its fields under today's names."""

    def fields(change: RowChange) -> RowChange:
        whole = repo.rows.get(change.key, {})
        before = current_values({f.field: f.before for f in change.fields if not missing(f.before)}, whole, name)
        after = current_values({f.field: f.after for f in change.fields if not missing(f.after)}, whole, name)
        return RowChange(change.key, tuple(
            FieldChange(one, before.get(one, MISSING), after.get(one, MISSING)) for one in sorted({*before, *after})
        ))

    return replace(
        repo, name=name, category=folder_by_name(name) or repo.category,
        changed=[fields(one) for one in repo.changed],
        rows={key: current_values(row, row, name) for key, row in repo.rows.items()},
    )


#: The equal fields two rows need beside their names to be one row renamed.
FEWEST_EQUAL = bot_parameter(4, why="a row of a name and a few figures can match another by chance")


def renamed_rows(repo: RepoDiff) -> RepoDiff:
    """``repo`` with each row removed and added again under another name as one row whose name changed.

    Two rows are one where every field but the name is equal, and no other row removed or added
    matches either.
    """
    def rest(key: str) -> str:
        row = repo.rows.get(key, {})
        held = {name: value for name, value in row.items() if name != "name"}
        return json.dumps(held, sort_keys=True, default=str) if "name" in row and len(held) >= FEWEST_EQUAL else ""

    gone = {key: rest(key) for key in repo.removed}
    came = {key: rest(key) for key in repo.added}
    once = {said for said, count in Counter(gone.values()).items() if said and count == 1}
    once &= {said for said, count in Counter(came.values()).items() if count == 1}
    pairs = {new: old for new, said in came.items() if said in once for old, was in gone.items() if was == said}
    if not pairs:
        return repo
    olds = set(pairs.values())
    changes = [RowChange(new, (FieldChange("name", repo.rows[old]["name"], repo.rows[new]["name"]),))
               for new, old in pairs.items()]
    return replace(
        repo,
        added=[key for key in repo.added if key not in pairs],
        removed=[key for key in repo.removed if key not in olds],
        changed=[*repo.changed, *changes],
        order=[key for key in repo.order if key not in olds],
        rows={key: row for key, row in repo.rows.items() if key not in olds},
    )
