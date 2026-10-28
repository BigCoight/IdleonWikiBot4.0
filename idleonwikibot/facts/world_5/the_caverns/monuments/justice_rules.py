"""How the Justice monument picks its next case, and the marks a verdict leaves for later picks.

The monument keeps its state in its screen's ``_GenINFO``: a slot per currency,
named by the verdict code's own loop::

    this._DT1 = "m,c,h,d,r" ... I[Math.round(132 + s + 4 * Math.floor(s / 4))] += JusticeAccept(letter)

so ``m`` is slot 132, ``c`` 133, ``h`` 134, ``d`` 135 and ``r`` 140. The case
being heard is the slot ``HolesInfo[62]`` is read at; the cases heard so far the
slot the picker counts with ``0 == (heard + 1) % N``. Marks live on
``_GenINFO[143].h``: ``TimmyRejections``, ``ChestMag`` and the rest.

The picker splits on ``0 == (heard + 1) % N`` (every ``N``-th case is the
harbinger's) and, in each branch, sets the case: a number, a ``randomInt``
range, a list, or a redraw (``for (; <excluded>; ) case = randomInt(0, cases - 1)``
draws again while any excluded part holds). Each pick is read with the tests
guarding it (``core.extract.guards``) as **atoms**:

- ``{"every": N, "at": r}``: the cases heard plus one leave ``r`` over ``N``;
- ``{"stat": letter, "op": op, "value": n}``: a currency compared with a number;
- ``{"mark": name, "op": op, "value": n}``: a mark's count compared;
- ``{"mark": name, "held": bool}``: a mark held, or not;
- ``{"case": op, "value": n}``: the case drawn compared (a redraw's exclusions);
- ``{"npc": n}``: the case's speaker (``HolesInfo[62][case]``'s first field);
- ``{"verdict": n}``: the verdict given (``this._DN1``: 0 approve, 1 reject);
- ``{"chance": expression}``: ``randomFloat() < expression``, its slots named by letter;
- ``{"not": [atoms]}``: a test negated whole;
- ``{"code": text}``: a test of no known kind, kept as written.

The changes: every assignment to a currency or a mark under a case, speaker or verdict test.

Every test is read on its syntax tree, and an expression is written from the tree with
its slots, marks and verdict amounts named.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.world_5.the_caverns.monuments.justice_reader import JusticeRules
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class JusticeRulesRecord(Model):
    """The ``justice_rules`` record."""

    #: Each currency letter and its slot.
    letters: dict[str, int]
    #: The harbinger's turn: every this many cases.
    every: int
    #: Each pick: the case, range or list, and its tests.
    picks: list[dict[str, Json]]
    #: Each part of the redraw: a case drawn while it holds is drawn again.
    redraws: list[dict[str, Json]]
    #: Each change to a currency (``stat``) or a mark under a case, speaker or verdict test.
    changes: list[dict[str, Json]]


#: How the Justice monument picks its next case.
JUSTICE_RULES = Fact(
    name="justice_rules",
    at=WHOLE_FILE,
    about="how the Justice monument picks its next case, and the marks a verdict leaves for later picks",
    read=JusticeRules(),
    gives=JusticeRulesRecord,
    place=Place("The Caverns", "Monuments"),
)
