"""One row of a hand-kept override file, typed: what a person wrote, checked for its shape on load."""

from __future__ import annotations

from collections.abc import Mapping
from typing import ClassVar, Self

from pydantic import BaseModel, ConfigDict

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.models._core.field_reads import is_list, own_attributes


class OverrideRow(BaseModel):
    """A row of an override file. One shape per file; a file whose rows take two shapes declares
    two variants and loads their union. Loading checks the shape only and needs no build; a
    check against a build is an override claim (``core/wiki/override_claims.py``)."""

    model_config = ConfigDict(frozen=True, extra="forbid")


class Evidence(OverrideRow):
    """A name the build holds in no field of its own, kept with the text that shows it: the
    item ``item`` must still say ``text`` in its ``field`` (a dotted path on the item)."""

    item: str
    field: str
    text: str


class OverrideFile(OverrideRow):
    """A whole override file: its tables as fields, each row an :class:`OverrideRow`. Each file under
    ``overrides/`` has one, in ``models/overrides/<folder>/<stem>.py``; read by ``override_file``."""

    #: The file's stem, as ``FOLDER_OF`` names it.
    stem: ClassVar[str]

    @classmethod
    def of(cls, document: Mapping[str, Json]) -> Self:
        """``document`` (the file as TOML reads it) as this file's model.

        Raises:
            pydantic.ValidationError: If a table or row does not fit.
        """
        return cls.model_validate(document)

    def table(self, name: str) -> list[OverrideRow]:
        """The file's table ``name``, its rows in the file's order.

        Raises:
            KeyError: If the file holds no table of rows by that name.
        """
        held = own_attributes(self).get(name)
        found = held if is_list(held) else []
        rows = [one for one in found if isinstance(one, OverrideRow)]
        if not is_list(held) or len(rows) != len(found):
            raise KeyError(f"{self.stem} holds no table of rows named {name!r}")
        return rows

