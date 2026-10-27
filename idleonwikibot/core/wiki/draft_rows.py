"""A drafted table's row model and View, built live and written as ``new-subject`` writes them.

A drafted table is a column table: its columns read the repository's own fields and record
paths (``scaling.x1``) as they stand, so its row model keeps the model's field names and types
(the annotation as the model writes it, ``DisplayText`` included) and is read by the columns
directly. Its View starts as the repository's rows as they stand: the place for the joins,
grouping and maths the page comes to need.
"""

from __future__ import annotations

import builtins
import inspect
import re
import sys
from typing import Annotated, Any

from pydantic import create_model

from idleonwikibot.core.wiki.row import Row
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.base import Repository


def row_name(subject: str, table: str) -> str:
    """``GuildsUpgradeRow`` for the ``upgrade`` table of ``Guilds``."""
    return f"{subject}{table[:1].upper()}{table[1:]}Row"


def view_name(subject: str, table: str) -> str:
    return f"{subject}{table[:1].upper()}{table[1:]}View"


def live_row(subject: str, table: str, model: type[Model]) -> type[Row[Model]]:
    """The row model of a drafted table, as a class: every field of ``model``, typed alike."""
    fields: dict[str, Any] = {
        name: (Annotated[(info.annotation, *info.metadata)] if info.metadata else info.annotation, ...)
        for name, info in model.model_fields.items()
    }
    made: type[Row[Model]] = create_model(row_name(subject, table), __base__=Row[model], **fields)  # type: ignore[valid-type]
    return made


def _written_annotations(model: type[Model]) -> dict[str, str]:
    """Each field's annotation as the model's own source writes it, base classes included."""
    found: dict[str, str] = {}
    for klass in reversed(model.__mro__):
        found |= {name: str(text) for name, text in inspect.get_annotations(klass).items()}
    return {name: found[name] for name in model.model_fields}


def _imports(text: str, model: type[Model]) -> set[str]:
    """The imports a written annotation takes, from where each name is defined."""
    home = sys.modules[model.__module__]
    out: set[str] = set()
    for name in set(re.findall(r"[A-Za-z_]\w*", text)):
        if hasattr(builtins, name) or name == "None" or not hasattr(home, name):
            continue
        held = getattr(home, name)
        module = getattr(held, "__module__", "")
        if getattr(sys.modules.get(module), name, None) is not held:
            module = next(one for one, loaded in sorted(sys.modules.items())
                          if one.startswith("idleonwikibot.models") and getattr(loaded, name, None) is held)
        out.add(f"from {module} import {name}")
    return out


def row_source(subject: str, table: str, model: type[Model]) -> tuple[str, set[str]]:
    """The row model as the subject's module writes it, and the imports it takes."""
    written = _written_annotations(model)
    imports = {f"from {model.__module__} import {model.__name__}"}
    for text in written.values():
        imports |= _imports(text, model)
    fields = "\n".join(f"    {name}: {text}" for name, text in written.items())
    return (f"class {row_name(subject, table)}(Row[{model.__name__}]):\n"
            f'    """A row of the ``{table}`` table: `{model.__name__}`\'s fields, read by the columns as they stand."""\n\n'
            f"{fields}\n"), imports


def view_source(subject: str, tables: list[tuple[str, type[Repository[Any]]]]) -> str:
    """The subject's View module: one View per table over its repository's rows."""
    imports = sorted({line for _table, repo in tables for line in (
        f"from {repo.__module__} import {repo.__name__}",
        f"from {repo.model_class().__module__} import {repo.model_class().__name__}")})
    views = "\n\n".join(
        f"class {view_name(subject, table)}(View[{repo.model_class().__name__}]):\n"
        f'    """The ``{table}`` table\'s rows: `{repo.__name__}`\'s, as they stand. Joins, grouping and\n'
        f'    the maths the page needs are built here."""\n\n'
        f"    rows_from: {repo.__name__}\n\n"
        f"    def build(self) -> None:\n"
        f"        for key, one in self.rows_from.items():\n"
        f"            self.add(key, one)\n"
        for table, repo in tables)
    return (f'"""The {subject} page\'s Views: each table\'s rows, built for the build being sent."""\n\n'
            "from __future__ import annotations\n\n"
            "from idleonwikibot.repos._core.view import View\n" + "\n".join(imports) + f"\n\n\n{views}")
