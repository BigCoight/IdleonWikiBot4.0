"""Every bonus the game scales by Divinity's God Rank, from the rules that read it.

God Rank is ``Divinity[25] - 10``: the gods pleased past the tenth. A rule
reads it as ``max(0, Divinity[25] - N)``, the ranks past ``N - 10``, either
times a term or as the power of one::

    max(0, Divinity[25] - 10) * getbonus2(1, 507, -1)                 talent 507, per rank
    Ninja("EmporiumBonus", 33, 0) * max(0, Divinity[25] - 10) * 0.05  Jade Emporium 33, per rank
    pow(Thingies("CoralKidUpgBonus", 11, 0) / 100 + 1, max(0, Divinity[25] - 35))   per rank past 25

Each entry names the rule it is in (``block`` and ``key``, the ``if ("Max" ==
e)`` or ``"Max" == e ? ...`` of ``DamageDealed``), the term (``by``, canonical text, as the bonus flow
writes its terms), the ranks it starts past (``past``), its ``form``
(``times`` or ``power``), the number a ``times`` term is also scaled by
(``scale``), and the values of the rule's argument a branch sends elsewhere
first (``unless``: ``2 == t ? ... : <this>`` skips god 2). A screen's display
of a figure (an ``_event_``) is no rule and no entry.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.facts.shapes.collect import Collect, Method
from idleonwikibot.facts.shapes.composite import Is
from idleonwikibot.facts.shapes.holes import Code, HoleType, Int, Number
from idleonwikibot.models._core.base import Model

#: The ranks past ``from - 10``, as a rule reads them.
RANK = "Math.max(0, Divinity[25] - $from)"
#: Each form a rule scales by God Rank, ``times`` or ``power``.
PATTERNS = (
    f"$by * {RANK} * $scale",
    f"$by * {RANK}",
    f"{RANK} * $by",
    f"Math.pow($by, {RANK})",
)
HOLES: dict[str, HoleType] = {"by": Code(), "from": Int(), "scale": Number()}
#: The rank ``Divinity[25]`` holds at the first God Rank: ten gods pleased.
GODS = 10
#: A rule is a custom block: ``<behaviour>._customBlock_<block>``.
BLOCK = "._customBlock_"


def _terms(groups: dict[str, list[dict[str, Any]]]) -> Record:
    """Each rule's terms, once each, ``past`` the gods before the first rank.

    Raises:
        FactNotFound: If no rule reads God Rank.
    """
    terms: list[dict[str, Any]] = []
    for group, entries in groups.items():
        if BLOCK not in group:
            continue
        for values in entries:
            power = values["power"] and "scale" not in values and str(values["by"]).endswith("/ 100 + 1")
            one = {
                "block": group.split(BLOCK, 1)[1], "key": values["key"], "by": str(values["by"]),
                "past": int(values["from"]) - GODS, "form": "power" if power else "times",
                "scale": float(values.get("scale", 1)), "unless": values["unless"],
            }
            if one not in terms:
                terms.append(one)
    if not terms:
        raise FactNotFound("no rule reads God Rank (max(0, Divinity[25] - N))")
    return {"terms": terms}


class GodRankTerm(Model):
    """One bonus a rule scales by God Rank."""

    block: str
    key: str | None = None
    by: str
    past: int
    form: str
    scale: float = 1
    unless: list[int] = []

    class Meta:
        #: The code block, its rule key and the term's expression are the
        #: game's code, not what a player reads; the rank it starts past and
        #: how it scales are.
        hide = ("key", "block", "by")


class GodRankTermsRecord(Model):
    """The ``god_rank_terms`` record."""

    terms: list[GodRankTerm]


GOD_RANK_TERMS = Fact(
    name="god_rank_terms",
    at=WHOLE_FILE,
    about="every bonus a rule scales by Divinity's God Rank, with its rule and term",
    read=Collect(
        PATTERNS, holes=HOLES, by=Method(), least=0, keyed=True, whole=("power", Is("pow($_, $_)")), record=_terms,
    ),
    gives=GodRankTermsRecord,
)
