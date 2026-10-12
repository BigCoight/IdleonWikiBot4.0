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

import re

from tree_sitter import Node

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

QUANTITY = 'c.asNumber(a.engine.getGameAttribute("DNSM").h.HoleozDNm)'
#: What a gadget formula may hold once the code is rewritten.
FORMULA = re.compile(r"^[L0-9.+\-*/(), ]*$")
#: The gadget's functions a formula may call.
CALLS = re.compile(r"\b(?:log|max)\(")


def _number(text: str) -> str:
    """``5e3`` as ``5000``."""
    return re.sub(r"\b(\d+(?:\.\d+)?)e(\d+)\b", lambda m: f"{float(m.group(0)):g}" if "e" in f"{float(m.group(0)):g}"
                  else str(int(float(m.group(0)))), text)


def _formula(code: str, log_base: str) -> str:
    """One branch's ``x`` in the gadget's language, on ``L``."""
    text = code.replace(QUANTITY, "L")
    text = text.replace("k._customBlock_getLOG(L)", f"(log(max(L, 1)) / {log_base})").replace("Math.max(", "max(")
    text = _number(text)
    if not FORMULA.match(CALLS.sub("(", text)):
        raise FactNotFound(f"measurement quantity: {code!r} is not a formula of the quantity")
    return text


def read_measurement_rules(root: Node, source: bytes) -> Record:
    """Each type's ``x`` and the multiplier's numbers.

    Raises:
        FactNotFound: If either rule, or getLOG, is not as written above.
    """
    text = source.decode("utf-8", errors="replace")
    log = re.search(r"_customBlock_getLOG=function\(e\)\{return Math\.log\(Math\.max\(e,1\)\)/([\d.]+)\}", text)
    start = text.find('if("MeasurementQTYfound"==e){')
    stop = text.find('if("MeasurementMulti"==e)', start)
    multi = re.search(r'if\("MeasurementMulti"==e\)return (\d+)>(\S+?)\?1\+(\d+)\*\2/(\d+):1\+\(\3\*\2\+(\d+)\*\(\2-\1\)\)/\4;',
                      text[stop:stop + 600])
    if not log or start < 0 or stop < 0 or not multi:
        raise FactNotFound("measurement rules: getLOG, MeasurementQTYfound or MeasurementMulti not as expected")
    body = text[start:stop]
    types: dict[str, str | None] = {}
    branches = list(re.finditer(r"(?:if\((\d+)==t\)(?:\{for\(|return )|return (\d+)==t\?\()", body))
    for at, found in enumerate(branches):
        kind = found.group(1) or found.group(2)
        # A branch runs to the next one's start.
        branch = body[found.end(): branches[at + 1].start() if at + 1 < len(branches) else len(body)]
        chosen = re.search(r"99==i\?(.+?):(?:a\.engine\.getGameAttribute\(\"DNSM\"\)\.h\.HoleozDNm)", branch)
        types[kind] = None if chosen is None else _formula(chosen.group(1), log.group(1))
    if len(types) < 2:
        raise FactNotFound(f"measurement rules: {len(types)} quantity types found")
    below, _, low, per, high = multi.groups()
    return {"types": types, "below": float(below), "low": float(low), "high": float(high), "per": float(per)}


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
    read=read_measurement_rules,
    gives=MeasurementRulesRecord,
)
