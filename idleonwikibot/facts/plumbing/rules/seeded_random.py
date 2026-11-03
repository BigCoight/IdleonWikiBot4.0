"""The game's seeded generator, the class it names ``Rand``: what ``makeRandom(seed)`` builds.

``getRandom()`` is ``rng.rand()``. The class seeds two multiply-with-carry
halves, the second from a MurmurHash3 mix of the seed, and steps both on
every draw::

    hash(e, t = 5381): e = imul(e, mixA); t ^= e = imul(rotl(e, rotA), mixB)
                       t = imul(rotl(t, rotB), mixC) + mixD
                       t = imul(t ^ t >> fold1, mixE); (t = imul(t ^ t >> fold2, mixF)) ^ t >> fold3
    init(e):  seed = e; seed2 = hash(e); a zero seed is replaced
    rand():   seed  = (mask & seed)  * mul1 + (seed  >> shift)
              seed2 = (mask & seed2) * mul2 + (seed2 >> shift)
              (keep & (seed << shift) + seed2) % modulus / modulus

Every constant is read here; :mod:`core.logic.seeded_random` runs them.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Name
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.models.plumbing.rules.seeded_random import SeededRandomRecord
from idleonwikibot.repos._core.places import Place

_HOLES = (
    "hashStart", "mixA", "rotA", "rotAback", "mixB", "rotB", "rotBback", "mixC", "mixD",
    "fold1", "mixE", "fold2", "mixF", "fold3", "zeroSeed", "zeroSeed2",
    "mask", "mul1", "mul2", "shift", "keep", "modulus",
)

SEEDED_RANDOM = Fact(
    name="seeded_random",
    at=WHOLE_FILE,
    about="the constants of the game's seeded generator, Rand",
    read=Pieces(
        anchor=(Name("seed2"), Name("_mul")),
        pieces=(
            "return null == t && (t = $hashStart), e = engine._mul(e, $mixA),"
            " t ^= e = engine._mul(e << $rotA | e >>> $rotAback, $mixB),"
            " t = engine._mul(t << $rotB | t >>> $rotBback, $mixC) + $mixD,"
            " t = engine._mul(t ^ t >> $fold1, $mixE),"
            " (t = engine._mul(t ^ t >> $fold2, $mixF)) ^ t >> $fold3",
            "this.seed == 0 && (this.seed = $zeroSeed)",
            "this.seed2 == 0 && (this.seed2 = $zeroSeed2)",
            Same("this.seed = ($mask & this.seed) * $mul1 + (this.seed >> $shift)"),
            Same("this.seed2 = ($mask & this.seed2) * $mul2 + (this.seed2 >> $shift)"),
            "($keep & (this.seed << $shift) + this.seed2) % $modulus / $modulus",
        ),
        holes=dict.fromkeys(_HOLES, Int()),
    ),
    gives=SeededRandomRecord,
    place=Place("Rules"),
)
