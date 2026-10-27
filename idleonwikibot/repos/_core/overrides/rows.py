"""An override file's rows loaded into their typed shape, once."""

from __future__ import annotations

from functools import cache
from typing import Any

from pydantic import TypeAdapter

from idleonwikibot.repos._core.overrides.loader import load


@cache
def override_rows(name: str, table: str, shape: Any) -> tuple[Any, ...]:
    """The ``[[table]]`` rows of override file ``name``, each validated as ``shape`` (a model, or a
    union of a file's variants).

    Raises:
        pydantic.ValidationError: A row has no shape ``shape`` allows: a field missing, misspelt
            or of the wrong type. Raised on load, before any page is built from it.
    """
    adapter: TypeAdapter[Any] = TypeAdapter(shape)
    return tuple(adapter.validate_python(one) for one in load(name).get(table, []))
