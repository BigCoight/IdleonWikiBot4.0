"""How a value is written on a page, where the notation is not obvious.

A drop chance is the one that matters. It is a probability written as a decimal,
and it has to be written *positionally* -- ``0.00001`` and not ``1e-05`` -- for
two reasons: the wiki's templates do arithmetic on it, and a reader comparing a
page against the last one should see a number that changed rather than a
notation that did.
"""

from __future__ import annotations

from decimal import Decimal


def number(value: float) -> str:
    """A number in full, without an exponent and without trailing zeros.

    Python's own repr switches to an exponent below ``0.0001``, which is where
    most drop chances live, so the shortest exact decimal is taken and then
    written out in full.
    """
    text = f"{Decimal(repr(float(value))):f}"
    if "." not in text:
        return text
    return text.rstrip("0").rstrip(".") or "0"
