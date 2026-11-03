"""SeededRandomRecord."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class SeededRandomRecord(Model):
    """The constants of the game's seeded generator (``Rand``), named as the hash and steps use them."""

    #: The hash's starting value where no second argument is given.
    hash_start: int
    mix_a: int
    rot_a: int
    rot_aback: int
    mix_b: int
    rot_b: int
    rot_bback: int
    mix_c: int
    mix_d: int
    fold1: int
    mix_e: int
    fold2: int
    mix_f: int
    fold3: int
    #: What a zero seed is replaced with, for each half.
    zero_seed: int
    zero_seed2: int
    #: Each half's step: ``(mask & seed) * mul + (seed >> shift)``.
    mask: int
    mul1: int
    mul2: int
    shift: int
    #: The draw: ``(keep & (seed << shift) + seed2) % modulus / modulus``.
    keep: int
    modulus: int
