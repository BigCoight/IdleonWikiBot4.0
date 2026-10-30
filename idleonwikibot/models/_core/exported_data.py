"""A data export read back: ``Category/RepoName -> row key -> row``, every row a map of JSON values."""

from __future__ import annotations

from pydantic import BaseModel, TypeAdapter

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.models._core.plain_values import ByKey

#: One exported row: its fields as the export wrote them.
type ExportedRow = dict[str, Json]

_ROWS: TypeAdapter[dict[str, ExportedRow]] = TypeAdapter(dict[str, ExportedRow])


def exported_rows(text: str | bytes) -> dict[str, ExportedRow]:
    """One repository's exported file read back: row key -> row.

    Raises:
        pydantic.ValidationError: If the file is not a map of rows.
    """
    return _ROWS.validate_json(text)


def exported_dump(model: BaseModel) -> dict[str, Json]:
    """``model`` as its repository's export writes it: by its keys, in JSON's own values."""
    found: dict[str, Json] = model.model_dump(by_alias=True, mode="json")
    return found


class ExportedData(ByKey):
    """A merged keyed export (a capture's ``data.json``), by repository key."""

    values: dict[str, dict[str, ExportedRow]]

    def rows(self, key: str) -> dict[str, ExportedRow]:
        """The rows of the repository exported under ``key``; none where this export has no such repository."""
        return self.values.get(key, {})

    def texts(self, key: str, field: str) -> dict[str, str]:
        """Each row of ``key`` that holds ``field`` as non-empty text, by row key, to that text."""
        return {name: text for name, row in self.rows(key).items() if isinstance(text := row.get(field), str) and text}


def whole_in(row: ExportedRow, field: str) -> int:
    """``row``'s ``field`` as a whole number; nothing, zero or blank is 0.

    Raises:
        TypeError: If the field holds a list or a map.
        ValueError: If it holds text that is not a number.
    """
    value = row.get(field)
    if isinstance(value, (list, dict)):
        raise TypeError(f"{field} holds {type(value).__name__}, not a number")
    return int(value or 0)
