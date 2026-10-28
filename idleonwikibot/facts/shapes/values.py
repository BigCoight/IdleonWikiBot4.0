"""What a shape reads, narrowed to the type its fact expects.

A hole reads JSON (:data:`Json`): a number, text, a flag, nothing, or a list or
map of these. A fact's record names the type it takes from each, here: a value
that is not that type refuses, so a patch that moves a list where a number was
is a refusal naming the path, never a wrong value passed on.
"""

from __future__ import annotations

from idleonwikibot.core.extract.game_values import Json


class ValueMismatch(ValueError):
    """A value a shape read is not the type its fact expects."""


def _step(value: Json, step: str | int) -> Json:
    if isinstance(step, str) and isinstance(value, dict) and step in value:
        return value[step]
    if isinstance(step, int) and isinstance(value, list) and -len(value) <= step < len(value):
        return value[step]
    raise ValueMismatch(f"no {step!r} in {str(value)[:60]}")


def dug[T](value: Json, kind: type[T], *path: str | int) -> T:
    """The value at ``path`` in ``value`` (each step a map's key or a list's
    index), which must be ``kind`` (a flag is no number).

    Raises:
        ValueMismatch: If a step is missing or the value is not ``kind``.
    """
    for step in path:
        value = _step(value, step)
    if isinstance(value, kind) and (kind is bool or not isinstance(value, bool)):
        return value
    raise ValueMismatch(f"{'.'.join(map(str, path)) or 'the value'} is not {kind.__name__}: {str(value)[:60]}")


def number(value: Json, *path: str | int) -> int | float:
    """The number at ``path`` in ``value``, whole or not, as read."""
    for step in path:
        value = _step(value, step)
    if isinstance(value, int | float) and not isinstance(value, bool):
        return value
    raise ValueMismatch(f"{'.'.join(map(str, path)) or 'the value'} is not a number: {str(value)[:60]}")


def maybe[T](value: Json, kind: type[T], *path: str | int) -> T | None:
    """:func:`dug`, None where the value at ``path`` is None."""
    for step in path:
        value = _step(value, step)
    return None if value is None else dug(value, kind)


def table(value: Json, *path: str | int) -> dict[str, Json]:
    """The map at ``path`` in ``value``."""
    return dug(value, dict, *path)


def entries(value: Json, *path: str | int) -> list[Json]:
    """The list at ``path`` in ``value``."""
    return dug(value, list, *path)


def rows(value: Json, *path: str | int) -> list[dict[str, Json]]:
    """The list of maps at ``path`` in ``value``."""
    return [table(one) for one in entries(value, *path)]


def whole(value: Json, *path: str | int) -> int:
    """The value at ``path`` as a whole number: a number, or text the code holds
    one as (a piece reads ``18`` from ``"18"``), converted as ``int`` does.

    Raises:
        ValueMismatch: If the value is no number nor text.
    """
    return int(_numeric(value, path))


def decimal(value: Json, *path: str | int) -> float:
    """The value at ``path`` as a float: a number, or text the code holds one as,
    converted as ``float`` does.

    Raises:
        ValueMismatch: If the value is no number nor text.
    """
    return float(_numeric(value, path))


def _numeric(value: Json, path: tuple[str | int, ...]) -> int | float | str:
    for step in path:
        value = _step(value, step)
    if isinstance(value, int | float | str):
        return value
    raise ValueMismatch(f"{'.'.join(map(str, path)) or 'the value'} is not a number or text: {str(value)[:60]}")
