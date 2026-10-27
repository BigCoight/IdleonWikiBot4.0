"""Check every column declared ``refers=`` against the repository it names.

A column a model binds with ``column(n, refers="SpecificItemRepo")`` holds keys
of that repository. The check reads each built row's value and reports, as a
problem of the version, every value that is not one of the named repository's
keys. Under ``--strict`` that raises, as every problem does.

**Empty values are not references.** ``None`` and the empty string are a row
naming nothing, and are not checked. Every other value is, including the
game's padding words: a column whose rows say ``Blank`` where they name nothing
fails the check until a model reads that word as absent, which is the point.
"""

from __future__ import annotations

from collections.abc import Iterable
from typing import Any

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import REFERS_KEY
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.registry import by_name

#: How many unmatched values one problem names before counting the rest.
SHOWN = 5


def references(model: type[Model]) -> dict[str, str]:
    """Each field of a model declared ``refers=``, with the repository it names."""
    found: dict[str, str] = {}
    for name, field in model.model_fields.items():
        extra = field.json_schema_extra
        if isinstance(extra, dict) and isinstance(extra.get(REFERS_KEY), str):
            found[name] = str(extra[REFERS_KEY])
    return found


def check_references(built: Iterable[Repository[Any]]) -> int:
    """Report every referring value that is not a key of its repository.

    Returns:
        How many values were checked, so a caller can say the check ran.

    Raises:
        KeyError: If a declaration names no repository. A misspelt name would
            otherwise check nothing and report nothing.
    """
    checked = 0
    for repo in built:
        try:
            model = type(repo).model_class()
        except TypeError:
            # A repository of several row models declares none, and so no column.
            continue
        for field, target_name in references(model).items():
            target = Loader.for_version(repo.version).get(by_name(target_name))
            values = [
                str(value)
                for row in repo.as_list
                if (value := getattr(row, field, None)) not in (None, "")
            ]
            checked += len(values)
            missing = sorted({value for value in values if not target.contains(value)})
            if missing:
                shown = ", ".join(repr(one) for one in missing[:SHOWN])
                more = f" and {len(missing) - SHOWN} more" if len(missing) > SHOWN else ""
                repo.version.problem(
                    f"{type(repo).__name__}.{field}: {len(missing)} value(s) are not "
                    f"keys of {target_name}: {shown}{more}"
                )
    return checked


__all__ = ["check_references", "references"]
