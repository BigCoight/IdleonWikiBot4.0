"""ServerVar."""

from __future__ import annotations

from pydantic import TypeAdapter

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.models._core.base import Model

#: What one server variable holds.
ServerValue = int | float | str | list[int] | list[str]
_VALUE: TypeAdapter[ServerValue] = TypeAdapter(ServerValue)


class ServerVar(Model):
    """One field of the game server's ``_vars`` document.

    ``getServerVarLoad(name)`` and its string and list forms read these, and
    the game falls back to -1, ``""`` or ``[]`` for a name the document lacks.
    A value can change on the server without a patch; :attr:`taken` is when it
    was read and :attr:`updated` when the server says the document last
    changed.

    **The name is the server's own and is not always a description.** Several
    are test or placeholder keys the game never reads -- ``abc``, ``Test``,
    ``WhateverKeyYouWant`` -- and they are published as the server holds them.
    """

    name: str
    value: ServerValue
    taken: str
    updated: str | None = None

    def number(self) -> float | None:
        """The value where it is a number, as ``getServerVarLoad`` reads one; None for a text or a list."""
        return float(self.value) if isinstance(self.value, int | float) else None


def server_value(value: Json) -> ServerValue:
    """``value`` as :attr:`ServerVar.value` reads it.

    Raises:
        ValueError: If it is none of the kinds a server variable holds.
    """
    return _VALUE.validate_python(value)
