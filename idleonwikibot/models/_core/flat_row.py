"""A row a table without nesting holds, its values drawn out of the blocks it is made from."""

from __future__ import annotations

from collections.abc import Mapping


def filled(values: Mapping[str, object]) -> dict[str, object]:
    """``values`` without those holding nothing (None, empty text); a zero and a false are kept."""
    return {name: value for name, value in values.items() if value is not None and value != ""}
