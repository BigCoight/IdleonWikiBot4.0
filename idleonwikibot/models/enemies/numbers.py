"""A number written out in full, for text a model carries."""

from __future__ import annotations

from decimal import Decimal


def positional(value: float) -> str:
    """A number without an exponent and without trailing zeros.

    Python's own repr switches to an exponent below ``0.0001``, which is where
    most drop chances live, so the shortest exact decimal is taken and then
    written out in full.
    """
    text = f"{Decimal(repr(float(value))):f}"
    if "." not in text:
        return text
    return text.rstrip("0").rstrip(".") or "0"
