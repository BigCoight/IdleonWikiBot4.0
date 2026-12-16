"""Combined repositories read whole: every one the registry holds, the sources they join, and a capture's rows
joined as a live build would join them (``recompose``), so History stays continuous across a combined
repository's arrival."""

from __future__ import annotations

import typing
from collections.abc import Mapping

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.exported_data import ExportedRow
from idleonwikibot.repos._core.combined import AnyCombined

if typing.TYPE_CHECKING:
    from idleonwikibot.repos._core.stacked import AnyStacked


def recompose(
    keyed: Mapping[str, Mapping[str, ExportedRow]], combined: tuple[type[AnyCombined], ...],
) -> dict[str, dict[str, ExportedRow]]:
    """``keyed`` (``Folder/Repo -> rows``, as exported) with each combined repository it lacks joined from its sources.

    A capture that holds a combined repository already, or lacks its primary,
    is left as it is; a source the capture lacks adds no fields. Fields are
    read and written by their exported (camelCase) names.
    """
    from idleonwikibot.repos._core.places import key_of

    out = {key: dict(rows) for key, rows in keyed.items()}
    by_name = {key.rpartition("/")[2]: key for key in keyed}
    for repo in combined:
        if repo.primary.__name__ not in by_name or repo.__name__ in by_name:
            continue
        rows = {key: dict(row) for key, row in out[by_name[repo.primary.__name__]].items()}
        keys: list[str | None] = list(rows)
        for one in repo.joins:
            # A source the capture predates adds no fields: the capture did not have them.
            stored = out.get(by_name.get(one.repo.__name__, ""))
            if stored is None:
                continue
            model = one.repo.model_class()

            def read(row: ExportedRow, name: str, model: type[Model] = model) -> Json:
                return row.get(exported_name(model, name)) if name in model.model_fields else None

            under = one.matched(stored, read, keys)
            row_model = repo.model_class()
            for key, row in rows.items():
                found = stored.get(under[key], {}) if key in under else {}
                row.update({exported_name(row_model, one.named(name)): read(found, name) for name in one.fields()})
                if one.into is not None:
                    row[exported_name(row_model, one.into)] = stored.get(under[key]) if key in under else None
        out[key_of(repo.__name__)] = rows
    return out


def exported_name(model: type[Model], name: str) -> str:
    """The name field ``name`` is exported under: its alias."""
    info = model.model_fields[name]
    return info.serialization_alias or info.alias or name


def combined_repositories() -> tuple[type[AnyCombined], ...]:
    """Every combined repository, in the registry's order."""
    from idleonwikibot.repos._core.registry import all_repositories

    return tuple(repo for repo in all_repositories() if issubclass(repo, AnyCombined))


def source_names() -> frozenset[str]:
    """The class names of every repository a combined repository joins or a stacked one stacks: sources, which
    the changelog files no page for."""
    return frozenset(source.__name__ for repo in holding_repositories() for source in repo.sources())


def holding_repositories() -> tuple[type[AnyCombined] | type[AnyStacked], ...]:
    """Every combined and stacked repository: those whose rows hold their sources' rows."""
    from idleonwikibot.repos._core.stacked import stacked_repositories

    return (*combined_repositories(), *stacked_repositories())
