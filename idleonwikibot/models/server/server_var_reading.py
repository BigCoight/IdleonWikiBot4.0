"""ServerVarReading."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class ServerVarReading(Model):
    """The server's ``_vars`` document as one snapshot read it.

    The values change on the server without a patch, so each reading is kept:
    :attr:`taken` is when it was read, :attr:`bundle` the build installed then,
    and :attr:`updated` when the server says the document last changed.
    """

    taken: str
    bundle: str
    updated: str | None = None
    fields: dict[str, int | float | str | list[int] | list[str]]
