"""The game's seeded generator run in Python: ``makeRandom(seed)`` then ``getRandom()``.

The constants come from the build (``facts/plumbing/rules/seeded_random.py``);
this module only does the 32-bit arithmetic the bundle's JavaScript does, so a
patch that changes a constant changes the draws without an edit here.
"""

from __future__ import annotations

from typing import Protocol

from idleonwikibot.overrides.constants import bot_parameter

_BITS = bot_parameter(32, why="JavaScript's bitwise operators work on 32-bit integers")
_WORD = (1 << _BITS) - 1


class RandConstants(Protocol):
    """What the generator reads, as the ``seeded_random`` record names it."""

    @property
    def hash_start(self) -> int: ...
    @property
    def mix_a(self) -> int: ...
    @property
    def rot_a(self) -> int: ...
    @property
    def rot_aback(self) -> int: ...
    @property
    def mix_b(self) -> int: ...
    @property
    def rot_b(self) -> int: ...
    @property
    def rot_bback(self) -> int: ...
    @property
    def mix_c(self) -> int: ...
    @property
    def mix_d(self) -> int: ...
    @property
    def fold1(self) -> int: ...
    @property
    def mix_e(self) -> int: ...
    @property
    def fold2(self) -> int: ...
    @property
    def mix_f(self) -> int: ...
    @property
    def fold3(self) -> int: ...
    @property
    def zero_seed(self) -> int: ...
    @property
    def zero_seed2(self) -> int: ...
    @property
    def mask(self) -> int: ...
    @property
    def mul1(self) -> int: ...
    @property
    def mul2(self) -> int: ...
    @property
    def shift(self) -> int: ...
    @property
    def keep(self) -> int: ...
    @property
    def modulus(self) -> int: ...


def int32(value: int) -> int:
    """``value | 0`` in JavaScript: the low 32 bits, signed."""
    value &= _WORD
    return value - (1 << _BITS) if value >> (_BITS - 1) else value


def _rotl(value: int, left: int, right: int) -> int:
    """``value << left | value >>> right``."""
    return int32((value << left) | ((value & _WORD) >> right))


def _imul(a: int, b: int) -> int:
    return int32(a * b)


def seed_hash(constants: RandConstants, seed: int) -> int:
    """``Rand.hash(seed)``: the second half's seed."""
    c = constants
    e = _imul(seed, c.mix_a)
    e = _imul(_rotl(e, c.rot_a, c.rot_aback), c.mix_b)
    t = int32(c.hash_start ^ e)
    t = int32(_imul(_rotl(t, c.rot_b, c.rot_bback), c.mix_c) + c.mix_d)
    t = _imul(int32(t ^ (t >> c.fold1)), c.mix_e)
    t = _imul(int32(t ^ (t >> c.fold2)), c.mix_f)
    return int32(t ^ (t >> c.fold3))


class SeededRandom:
    """One ``new Rand(seed)``: each :meth:`rand` is the next ``getRandom()``."""

    def __init__(self, constants: RandConstants, seed: int) -> None:
        self._c = constants
        self._seed = int32(seed) or constants.zero_seed
        self._seed2 = seed_hash(constants, int32(seed)) or constants.zero_seed2

    def rand(self) -> float:
        """The next draw, from 0 up to but not including 1."""
        c = self._c
        self._seed = c.mul1 * (c.mask & self._seed) + (int32(self._seed) >> c.shift)
        self._seed2 = c.mul2 * (c.mask & self._seed2) + (int32(self._seed2) >> c.shift)
        return (c.keep & int32(int32(self._seed << c.shift) + self._seed2)) % c.modulus / c.modulus
