"""The key each star sign's bonuses are totalled under, read from the game's code.

A star sign's bonuses are text in ``StarSigns`` ("+5%_Mining_Efficency"), but
the formulas read them by key: Mining Efficiency reads
``DNSM.StarSigns["MiningEff"]``. The key is written in code, one block per
sign::

    if (D.contains(DNSM.StarSignsDL, "4")) {
        DNSM.StarSigns.MiningEff = 5 + DNSM.StarSigns.MiningEff;
        DNSM.StarSigns.MultiOre = 20 + DNSM.StarSigns.MultiOre;
    }

so this reads every such block: the sign's number and the keys it adds to, in
the order the block adds them, which is the order of the sign's bonuses.

**A sign with no block adds to no key** and is absent. A block naming a sign
twice keeps the first and is reported in ``repeated``.
"""

from __future__ import annotations

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import matches, text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models._core.base import Model

#: Every ``if`` whose test is a ``contains(<...>.StarSignsDL, "<n>")`` call.
_BLOCKS = (
    "((if_statement condition: (parenthesized_expression (call_expression"
    " arguments: (arguments (member_expression property: (property_identifier) @list)"
    " (string (string_fragment) @sign)))) consequence: (_) @body)"
    ' (#eq? @list "StarSignsDL"))'
)

#: A read of ``<...>.StarSigns.h.<key>`` inside a block.
_KEYS = (
    "((member_expression object: (member_expression object: (member_expression"
    " property: (property_identifier) @table) property: (property_identifier) @h)"
    " property: (property_identifier) @key)"
    ' (#eq? @table "StarSigns") (#eq? @h "h"))'
)
#: The same read by a quoted key, ``<...>.StarSigns.h["57a"]``: a sign whose
#: key starts with a digit (Breedabilli's ``57a`` and ``57b``).
_KEYS_QUOTED = (
    "((subscript_expression object: (member_expression object: (member_expression"
    " property: (property_identifier) @table) property: (property_identifier) @h)"
    " index: (string (string_fragment) @key))"
    ' (#eq? @table "StarSigns") (#eq? @h "h"))'
)


def read_star_sign_keys(root: Node, source: bytes) -> Record:
    """``{"signs": {number: [key, ...]}, "repeated": [number, ...]}``.

    Raises:
        FactNotFound: If no star sign block is found at all.
    """
    signs: dict[str, list[str]] = {}
    repeated: list[str] = []
    for found in matches(root, _BLOCKS):
        sign = text_of(found["sign"], source)
        if not sign.isdigit():
            continue
        keys: list[str] = []
        reads = [*matches(found["body"], _KEYS), *matches(found["body"], _KEYS_QUOTED)]
        for read in sorted(reads, key=lambda one: one["key"].start_byte):
            key = text_of(read["key"], source)
            if key not in keys:
                keys.append(key)
        if not keys:
            continue
        if sign in signs:
            repeated.append(sign)
            continue
        signs[sign] = keys
    if not signs:
        raise FactNotFound("no StarSignsDL block adds to a star sign key")
    return {"signs": signs, "repeated": sorted(set(repeated), key=int)}


class StarSignKeysRecord(Model):
    """The ``star_sign_keys`` record."""

    signs: dict[str, list[str]]
    repeated: list[Any]


STAR_SIGN_KEYS = Fact(
    name="star_sign_keys",
    at=WHOLE_FILE,
    about="the DNSM.StarSigns key each star sign's bonuses are totalled under",
    read=read_star_sign_keys,
    gives=StarSignKeysRecord,
)
