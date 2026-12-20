"""Whether a data page changed where no row holds the change: what a module reads by key."""

from __future__ import annotations

from pydantic import TypeAdapter, ValidationError

from idleonwikibot.core.extract.game_values import Json

_DOCUMENT: TypeAdapter[dict[str, Json]] = TypeAdapter(dict[str, Json])

#: A table's own parts that are its rows and how they are drawn, not values a module looks up.
_ROW_PARTS = frozenset({"rows", "fields", "key"})


def _is_rows(value: Json) -> bool:
    """A list of rows, which an article reaches by quoting a row's name."""
    return isinstance(value, list) and bool(value) and all(isinstance(one, dict) for one in value)


def _outside_rows(text: str) -> Json:
    """A data page without its notice, its lists of rows and its tables' rows and fields."""
    try:
        document = _DOCUMENT.validate_json(text)
    except ValidationError:
        return None
    kept: dict[str, Json] = {}
    for key, value in document.items():
        if key == "_generated" or _is_rows(value):
            continue
        if key == "_tables" and isinstance(value, dict):
            kept[key] = {
                name: {part: held for part, held in table.items() if part not in _ROW_PARTS}
                for name, table in value.items() if isinstance(table, dict)
            }
        else:
            kept[key] = value
    return kept


def changed_outside_rows(old_text: str, new_text: str) -> bool:
    """Whether the change is in a table's ``values`` or a top-level map: read by keys no
    article quotes, so every article drawing the page is a reader of it."""
    return _outside_rows(old_text) != _outside_rows(new_text)
