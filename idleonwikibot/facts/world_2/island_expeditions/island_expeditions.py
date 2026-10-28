"""World 2's islands and the Shimmer Island challenges, read from the islands' behaviour.

The islands screen (``scripts.ActorEvents_623``) builds its tables when it
starts, as pushes onto its own ``_GenINFO`` (:mod:`core.extract.pushed`), and
reads each back by index, each found by the code that draws it:

- ``[8]``, the islands' names, drawn with ``"ISLAND"`` after them;
- ``[7]``, what each island does;
- ``[19]`` and ``[20]``, each Shimmer challenge's sentence and the score it
  divides by.

**The costs are not a list.** Trigger ``"r"`` of ``_customEvent_IslandStuff``
counts the islands already unlocked (letters of ``OptionsListAccount[169]``)
and rebuilds ``_GenINFO[6]``, one cost per island, from that count; its
expression is stored for a repository to run. The start-up ``_GenINFO[6]`` is
replaced before it is shown. **The Shimmers a challenge awards** is the
expression that adds them to ``OptionsListAccount[173]``, stored the same way.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts._core.rules import RuleBranch
from idleonwikibot.facts.shapes.anchors import Screen
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.join import Join
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.facts.shapes.rules import ExpressionRule, GuardedRule, RuleSet
from idleonwikibot.facts.shapes.scratch import Pushed
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: The islands screen's behaviour.
SCREEN = Screen(named="scripts.ActorEvents_623")


class RulesRecord(Model):
    """``IslandExpeditionsRecord.rules``."""

    costs: RuleBranch
    shimmers: RuleBranch


class IslandExpeditionsRecord(Model):
    """The ``island_expeditions`` record."""

    names: list[str]
    descriptions: list[str]
    challenges: list[str]
    thresholds: list[int | float]
    rules: RulesRecord


ISLAND_EXPEDITIONS = Fact(
    name="island_expeditions",
    at=WHOLE_FILE,
    about="World 2's islands, their costs, and the Shimmer Island challenges",
    read=Join(
        {
            "lists": Pieces(
                anchor=SCREEN,
                pieces=(
                    'this._DT1 = "" + this._GenINFO[$names][this._DRI], $_, this._DT1 = "ISLAND"',
                    'this._DT1 = "" + this._GenINFO[$descriptions][this._DRI], this._DL1 = []',
                    'this._DT1 = "" + this._GenINFO[$challenges][this._GenINFO[$selected]]',
                    Same("pow(OptionsListAccount[181] / this._GenINFO[$thresholds][this._GenINFO[$selected]], 0.5)"),
                ),
                holes={
                    "names": Pushed(),
                    "descriptions": Pushed(),
                    "challenges": Pushed(),
                    "thresholds": Pushed(),
                    "selected": Int(),
                },
                checks=("selected",),
            ),
            "rules": RuleSet(
                {
                    "costs": GuardedRule(
                        "trigger r's rebuild of _GenINFO[6]",
                        ("_TRIGGEREDtext", ".", "indexOf", "(", '"', "r", '"'),
                        ("_GenINFO", "[", "6", "]", "=", "this", ".", "_DL1"),
                        SCREEN,
                    ),
                    "shimmers": ExpressionRule(
                        "the Shimmers a challenge awards",
                        (("Math", ".", "ceil"), ("OptionsListAccount", '"', ")", "[", "181"), ("_GenINFO", "[", "20")),
                        within=SCREEN,
                    ),
                },
                block=None,
            ),
        },
        flat=True,
    ),
    gives=IslandExpeditionsRecord,
    place=Place("Island Expeditions"),
)
