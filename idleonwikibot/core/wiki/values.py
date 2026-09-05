"""How a value is written on a page, where the notation is not obvious.

A drop chance is the one that matters. It is a probability written as a decimal,
and on an **entity page** it has to be written *positionally* -- ``0.00001`` and
not ``1e-05`` -- for two reasons: the wiki's templates do arithmetic on it, and a
reader comparing a page against the last one should see a number that changed
rather than a notation that did.

**A changelog line is neither of those things.** Nothing does arithmetic on it
and there is no last version of it to compare against -- it *is* the comparison,
and both sides are on the line already. So a changelog reads a number through
:func:`reading`, which falls back to scientific notation at both ends of the
scale, while an entity page keeps :func:`number`.
"""

from __future__ import annotations

from decimal import Decimal

#: The largest integer a double holds exactly, ``2**53``.
#:
#: **Past it every digit written out is an artefact.** The game's own source
#: says ``2e33`` for the Ancientfish's health; parsed to a double and printed as
#: an integer that is ``1999999999999999891150461974085632``, which is 34 digits
#: of precision the game never gave and this project invented. Measured over the
#: export: **125 of its 169,796 numbers** are here -- monster health, sell
#: prices, and the costs of upgrades, meals and bribes.
EXACT = 2**53

#: Below this a positional number is leading zeros a reader has to count.
#:
#: Measured the same way: **991 numbers** are smaller than this and every one of
#: them is a drop chance, down to ``1e-9``. At ``0.000001`` and above the zeros
#: can still be taken in at a glance, so that is where the line sits.
TINY = 1e-6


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


def scientific(value: float) -> str:
    """A number as a mantissa and a power of ten: ``2x10^33``, ``2x10^-9``.

    Written from the shortest exact decimal rather than from a fixed number of
    figures, so a value that is really ``2.5e19`` says ``2.5x10^19`` and one
    that is really ``2e33`` does not say ``2.000000x10^33``.

    Plain ``x`` and ``^`` rather than ``×`` and a superscript, because a
    changelog line is structure and has four renderers -- a terminal, a markdown
    document, the app and a wiki page -- and this is the one form all four can
    write.
    """
    text = f"{Decimal(repr(float(value))).normalize():E}"
    mantissa, _, exponent = text.partition("E")
    return f"{mantissa}x10^{int(exponent)}"


def reading(value: float) -> str:
    """A number as a person reads it, positionally where that is still shorter.

    The threshold is not a matter of taste at the top end: past :data:`EXACT`
    the positional digits are not the game's number, they are the double's. At
    the bottom it is readability, and :data:`TINY` says where.
    """
    size = abs(float(value))
    if size and (size >= EXACT or size < TINY):
        return scientific(value)
    return number(value)
