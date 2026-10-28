"""What Minau's measurements multiply by, as the game's code counts it.

``Holes("MeasurementQTYfound", t, 99)`` turns the quantity a measurement of type
``t`` counts (``HoleozDNm``: Gloomie kills, crops found, ...) into ``x``::

    if(0==t)return ...,99==i?k._customBlock_getLOG(c.asNumber(...HoleozDNm)):...
    if(1==t)return ...,99==i?c.asNumber(...HoleozDNm)/14:...

and ``Holes("MeasurementMulti", t)`` turns ``x`` into the multiplier::

    5>X?1+18*X/100:1+(18*X+8*(X-5))/100

``getLOG(e)`` is ``Math.log(Math.max(e,1))/2.30259``. A type whose branch
returns 0 (or is missing) counts nothing. Each type's ``x`` is written in the
calculator gadget's language on ``L``, the quantity typed.
"""

from __future__ import annotations

from dataclasses import dataclass

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.logic.canonical import Canon
from idleonwikibot.facts.shapes.branches import PerBranch
from idleonwikibot.facts.shapes.holes import Code, Number, Raw
from idleonwikibot.facts.shapes.join import InBlock, InBranch, Join
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.values import dug, table
from idleonwikibot.facts.shapes.written import Spliced
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: A type's ``x`` as the record writes it: the quantity as ``L``, ``getLOG`` as
#: its own formula (its divisor filled in by the record).
X = Spliced(
    names=(("DNSM.h.HoleozDNm", "L"),),
    calls=(("getLOG", "(log(max({0}, 1)) / {{log}})"),),
)

#: ``getLOG``: ``Math.log(Math.max(e, 1)) / divisor``.
GET_LOG = InBlock("getLOG", Pieces(("log(max($_, 1)) / $divisor",), holes={"divisor": Raw()}))

#: ``MeasurementMulti``: ``x`` scaled by ``low`` below ``below``, then by ``high`` more.
MULTI = InBranch("Holes", "MeasurementMulti", Pieces(
    ("$below > $x ? $x * $low / $per + 1 : (($x - $below) * $high + $x * $low) / $per + 1",),
    holes={"below": Number(), "x": Code(), "low": Number(), "high": Number(), "per": Number()},
))


@dataclass(frozen=True, slots=True)
class Counted:
    """What a type's branch gives when asked for ``x`` (``99 == i``): its
    formula of the quantity; None where it gives no such choice."""

    def read(self, node: Canon) -> str | None:
        raise NotImplementedError("a type's x needs the bundle")

    def read_from(self, node: Canon, source: bytes) -> str | None:
        for one in node.walk():
            if one.kind != "ternary" or len(one.children) != 3:
                continue
            test = one.children[0]
            if test.kind == "binary" and test.label == "==" and any(side.value == 99 for side in test.children):
                return X.read_from(one.children[1], source)
        return None

    def describe(self) -> str:
        return "a measurement type's x"


def _record(parts: dict[str, Json]) -> Record:
    """``{"types", "below", "low", "high", "per"}``."""
    divisor = dug(parts, str, "log", "divisor")
    multi = table(parts, "multi")
    types: dict[str, Json] = {
        key: None if x is None else dug(x, str).replace("{log}", divisor) for key, x in table(parts, "types").items()
    }
    return {"types": types, "below": multi["below"], "low": multi["low"], "high": multi["high"], "per": multi["per"]}


class MeasurementRulesRecord(Model):
    """The ``measurement_rules`` record: each type's ``x`` on the quantity ``L``
    (``None`` for a type that counts nothing), and the multiplier's numbers:
    ``1 + low * x / per`` below ``below``, and ``high * (x - below) / per`` more
    past it."""

    types: dict[str, str | None]
    below: float
    low: float
    high: float
    per: float


MEASUREMENT_RULES = Fact(
    name="measurement_rules",
    at=WHOLE_FILE,
    about="what each of Minau's measurement types multiplies by, from the quantity it counts",
    read=Join(
        {
            "types": InBranch(
                "Holes", "MeasurementQTYfound", PerBranch(arm=Counted(), keys=True),
            ),
            "log": GET_LOG,
            "multi": MULTI,
        },
        record=_record,
    ),
    gives=MeasurementRulesRecord,
    place=Place("The Caverns", "Measurements"),
)
