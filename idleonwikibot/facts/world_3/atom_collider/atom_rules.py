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

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.composite import Called, Terms
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.join import InBranch, Join
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.values import rows, table, whole
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: ``Math.round(11 + (Math.min(1, <Block>("<bonus>", n, 0)) + ...))``: each source opens one more atom.
AVAILABLE = InBranch("AtomCollider", "AtomsAvailableAtAll", Pieces(
    ("round($sum)",), holes={"sum": Terms(kinds=(("min(1, $call)", {"call": Called()}),))},
))

#: ``Math.round(20 + ([<times> *] <Block>("<bonus>", n, 0) + ...))``: each source raises every atom's cap.
MAX_LEVEL = InBranch("AtomCollider", "AtomMaxLv", Pieces(
    ("round($sum)",),
    holes={"sum": Terms(kinds=(
        ("$call * $times", {"call": Called(), "times": Int()}),
        ("$times * $call", {"call": Called(), "times": Int()}),
        ("$call", {"call": Called()}),
    ))},
))


def _record(parts: dict[str, Json]) -> Record:
    """``{"available": n, "opens": [...], "maxLevel": {"base": n, "sources": [...]}}``.

    Raises:
        FactNotFound: If either rule has no base or holds no source.
    """
    opened, raised = table(parts, "available", "sum"), table(parts, "most", "sum")
    opened_terms, raised_terms = rows(opened, "terms"), rows(raised, "terms")
    if opened["base"] is None or raised["base"] is None or not opened_terms or not raised_terms:
        raise FactNotFound("the Atom Collider's rules are not a base and sources")
    return {
        "available": whole(opened, "base"),
        "opens": [one["call"] for one in opened_terms],
        "maxLevel": {
            "base": whole(raised, "base"),
            "sources": [{**table(one, "call"), "times": one.get("times", 1)} for one in raised_terms],
        },
    }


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
    read=Join({"available": AVAILABLE, "most": MAX_LEVEL}, record=_record),
    gives=AtomRulesRecord,
    place=Place("Atom Collider"),
)
