"""The game's lists a rule's code reads by name: a game attribute's ``.h.HolesInfo`` reads ``HolesInfo``.

A stat formula's term calls a block of the game's code (``Holes("CosmoBonusQTY", 10, 0)``); the list
that block's branch reads is where the term's rows are, and the repositories declaring that list as
a section read them (`BonusTermRepo`).
"""

from __future__ import annotations

from idleonwikibot.core.bonuses.terms import game_attribute
from idleonwikibot.core.bonuses.vocabulary import DNSM_NAMES
from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.nodes import walk


def code_lists(code: str) -> frozenset[str]:
    """Every list the code reads by name: a game attribute's ``.h.<name>``, the totals table (`DNSM_NAMES`)
    aside. A save is read by its indexes (``Holes[1][0]``), never by ``.h``."""
    source = code.encode()
    found: set[str] = set()
    for node in walk(parse(source).root_node):
        holder = game_attribute(node, source)
        if holder is None or holder in DNSM_NAMES:
            continue
        held = node.parent
        named = held.parent if held is not None and held.type == "member_expression" else None
        if held is None or named is None or named.type != "member_expression":
            continue
        inner, outer = held.child_by_field_name("property"), named.child_by_field_name("property")
        if inner is not None and outer is not None and text_of(inner, source) == "h":
            found.add(text_of(outer, source))
    return frozenset(found)
