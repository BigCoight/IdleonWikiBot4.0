"""One row of a published table, typed: its fields are the data page's keys, in order.

A subject fills a row model and the data page is written from it: a misspelt field is a type
error, not a key no module reads. A field's name is the Python spelling of its key
(``max_bonus`` publishes ``maxBonus``). **A field left unset is left out** of the row, as a key a
dict never got; one set to None is written as null.
"""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel


class Row(BaseModel):
    """A row of a table a subject publishes."""

    model_config = ConfigDict(frozen=True, extra="forbid", alias_generator=to_camel, populate_by_name=True)

    def published(self) -> dict[str, Any]:
        """The row as the data page carries it: its set fields by their keys, in field order."""
        return self.model_dump(by_alias=True, exclude_unset=True)
