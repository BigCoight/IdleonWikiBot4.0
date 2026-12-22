"""A stored comparison under today's repository and field names (``overrides/names/renamed.toml``)."""

from __future__ import annotations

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
        diff=replace(stored.diff, repos=[_current(name, one) for name, one in repos.items()]),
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
