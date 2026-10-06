"""How many atoms the Atom Collider offers and how high each levels, from its rules.

``AtomCollider("AtomsAvailableAtAll")`` counts the atoms the collider shows::

    Math.round(11 + (Math.min(1, Windwalker("CompassBonus", 47)) + (... + Math.min(1, Minehead("BonusQTY", 7)) ...)))

so the first ``available`` atoms are open from the start and each source after
opens the next one, in the collider's order, whichever is gained first.
``AtomCollider("AtomMaxLv")`` is every atom's level cap::

    Math.round(20 + (10 * GamingStatType("SuperBitType", 23) + (Windwalker("CompassBonus", 53) + 20 * Summoning("EventShopOwned", 28))))

a base plus each source's value times its multiplier.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

AVAILABLE = re.compile(r"\"AtomsAvailableAtAll\"==e\)return Math\.round\((\d+)\+(.*?)\);if\(")
MAX_LEVEL = re.compile(r"\"AtomMaxLv\"==e\)return Math\.round\((\d+)\+(.*?)\);if\(")
#: One source: ``Math.min(1, <Block>("<bonus>", <number>, 0))``.
OPENS = re.compile(r"Math\.min\(1,\w\._customBlock_(\w+)\(\"(\w+)\",(\d+),0\)\)")
#: One source: ``[<times> *] <Block>("<bonus>", <number>, 0)``.
RAISES = re.compile(r"(?:(\d+)\*)?\w\._customBlock_(\w+)\(\"(\w+)\",(\d+),0\)")


def _one(pattern: re.Pattern[str], text: str, what: str) -> tuple[str, str]:
    found = set(pattern.findall(text))
    if len(found) != 1:
        raise FactNotFound(f"the Atom Collider's {what} rule is written {len(found)} ways, not one")
    base, terms = found.pop()
    return base, terms


def read_atom_rules(root: Node, source: bytes) -> Record:
    """``{"available": n, "opens": [...], "maxLevel": {"base": n, "sources": [...]}}``.

    Each source is ``{"block", "bonus", "number"}``; a level source also has
    ``times``, its multiplier.

    Raises:
        FactNotFound: If either rule is not found once, or holds no source.
    """
    text = source.decode("utf-8", "replace")
    available, opens_text = _one(AVAILABLE, text, "available atoms")
    base, raises_text = _one(MAX_LEVEL, text, "max level")
    opens = [{"block": block, "bonus": bonus, "number": int(number)}
             for block, bonus, number in OPENS.findall(opens_text)]
    raises = [{"block": block, "bonus": bonus, "number": int(number), "times": int(times or 1)}
              for times, block, bonus, number in RAISES.findall(raises_text)]
    if not opens or not raises:
        raise FactNotFound(f"the Atom Collider's rules name {len(opens)} opening and {len(raises)} level sources")
    return {"available": int(available), "opens": opens, "maxLevel": {"base": int(base), "sources": raises}}


class Open(Model):
    """One of ``AtomRulesRecord.opens``."""

    block: str
    bonus: str
    number: int


class Source(Model):
    """One of ``MaxLevel.sources``."""

    block: str
    bonus: str
    number: int
    times: int


class MaxLevel(Model):
    """``AtomRulesRecord.max_level``."""

    base: int
    sources: list[Source]


class AtomRulesRecord(Model):
    """The ``atom_rules`` record."""

    available: int
    opens: list[Open]
    max_level: MaxLevel


ATOM_RULES = Fact(
    name="atom_rules",
    at=WHOLE_FILE,
    about="how many atoms the Atom Collider offers and every atom's level cap",
    read=read_atom_rules,
    gives=AtomRulesRecord,
)
