"""What a save would export, computed before anything is written.

The model a save plans is compiled from its planned source into a module of its
own, never imported from the package, so the preview runs the declaration the
person is looking at rather than the one on disk. Rows are the ones the
labels' shape reads (:func:`.shapes.rows`), built with ``from_row`` and keyed as
the labels say; the TypeScript
interface comes from the exporter's own function.

**A hand-written ``build()`` is not run.** Its rows are previewed as
``from_row`` builds them, and the page says so: what the hand-written code adds
(a level read from a rule, a row split in two) appears only in the real export,
which the check after a save runs.
"""

from __future__ import annotations

import sys
import types
from dataclasses import dataclass, field
from itertools import count
from typing import Any

from idleonwikibot.core.export.json_export import compact, dump_model
from idleonwikibot.core.export.ts_export import interface
from idleonwikibot.core.tools.labelling.labels import TableLabels
from idleonwikibot.core.tools.labelling.shapes import Row
from idleonwikibot.models._core.base import Model

#: How many rows the preview shows.
ROWS_SHOWN = 20

_modules = count()


@dataclass(slots=True)
class Preview:
    """The rows and interface a save would export."""

    json: str = ""
    typescript: str = ""
    #: Rows ``from_row`` refused, as the repository would report them.
    problems: list[str] = field(default_factory=list)
    rows: int = 0
    #: Rows the labels' ``never_shown`` leaves out.
    left_out: int = 0
    #: The first rows as the export writes them, key first, for the table.
    table: list[dict[str, Any]] = field(default_factory=list)


def compiled_model(source: str, name: str) -> type[Model]:
    """The model class ``source`` declares, compiled into a fresh module.

    Raises:
        ValueError: If the source does not declare ``name`` as a model.
    """
    module_name = f"idleonwikibot._labelling_preview_{next(_modules)}"
    module = types.ModuleType(module_name)
    # Pydantic resolves the postponed annotations through the module's entry in
    # `sys.modules`, so the module is registered while the class is built.
    sys.modules[module_name] = module
    try:
        exec(compile(source, f"<{name} preview>", "exec"), module.__dict__)  # noqa: S102
    finally:
        del sys.modules[module_name]
    found = module.__dict__.get(name)
    if not (isinstance(found, type) and issubclass(found, Model)):
        raise ValueError(f"The planned source declares no model {name}")
    return found


def preview(labels: TableLabels, model_source: str, rows: list[Row]) -> Preview:
    """The keyed export and the TypeScript interface the labels would produce."""
    model = compiled_model(model_source, labels.name)
    shown = Preview()
    keyed: dict[str, Any] = {}
    for one in rows:
        where = ":".join(map(str, one.place))
        levels = dict(zip(labels.shape.levels, one.place, strict=False))
        try:
            row = model.from_row(one.cells, **levels)
        except ValueError as error:
            shown.problems.append(f"{labels.section} row {where}: {error}")
            continue
        if any(str(getattr(row, rule.field)) == rule.value for rule in labels.never_shown):
            shown.left_out += 1
            continue
        shown.rows += 1
        key = str(getattr(row, labels.key)) if labels.key else where
        if len(keyed) < ROWS_SHOWN and key not in keyed:
            keyed[key] = dump_model(row)
    shown.json = compact(keyed)
    shown.table = [{"key": key, **values} for key, values in keyed.items()]
    shown.typescript, _ = interface(model)
    return shown


__all__ = ["Preview", "compiled_model", "preview"]
