"""Every rule input the compiler reduced to a letter, with a verdict on each.

592 of them across 481 rules on 1.20c -- ``t`` 450 times, ``i`` 129, ``s`` 11,
``r`` once, ``n`` once. The name belongs to the rule and not to the letter:
``t`` is the atom in ``AtomCollider.AtomBonuses`` and something else in the
branch below it.

**The evidence rule is settled and is not relaxed here.** A match requires the
container prefix, because without it ``e[t]`` reads as evidence that ``t``
indexes a container called ``e``, and ``e`` is whatever the compiler last parked
there. Requiring the prefix cost 11 of 141 candidates and all 11 were a minified
name being read as a name.

Ranks come from `core.tools.reports.logic_inputs` unchanged, so the round the
report prints and the queue the app shows cannot drift:

===== =====================================================================
1     The input indexes exactly one named container, more than once. Strong.
2     The same with a single site. Strong, and thinner.
3     Only literals it is compared against, or what callers pass. Weak, and
      it names nothing -- ``t == "MINING"`` says the input is a skill and
      not what to call it.
4     Nothing at all. ``unreachable``, and no amount of looking harder at the
      game will change it: the game does not explain this input anywhere.
===== =====================================================================
"""

from __future__ import annotations

from idleonwikibot.core.logic.rules import RuleRecord
from idleonwikibot.core.naming.verdicts import (
    Route,
    Row,
    Strength,
    Verdict,
    judge,
)
from idleonwikibot.core.tools.reports.logic_inputs import Proposal, proposals
from idleonwikibot.repos._core.overrides import PROPOSED, logic_inputs

SUBJECT = "rule input"

#: Ranks whose evidence can carry a name. Rank 3 has evidence and no name in it;
#: rank 4 has neither.
_NAMING_RANKS = (1, 2)


def _route(item: Proposal) -> Route | None:
    """What the corpus says about this input, if anything."""
    if item.rank in _NAMING_RANKS:
        return Route(
            origin="corpus",
            strength=Strength.STRONG,
            name=item.proposed,
            evidence=item.evidence(),
        )
    if item.rank == 3:
        return Route(
            origin="corpus",
            strength=Strength.WEAK,
            name=None,
            evidence=item.evidence(),
        )
    return None


def collect(rules: dict[str, RuleRecord]) -> list[Row]:
    """Every ``(rule, input)`` pair in the corpus, judged.

    Args:
        rules: The deciphered corpus, as `logic.rules.load_rules` returns it.
    """
    recorded = logic_inputs()
    rows: list[Row] = []
    for item in proposals(rules):
        key = f"{item.rule}:{item.name}"
        stored = recorded.get((item.rule, item.name))
        route = _route(item)
        routes = (route,) if route else ()

        if stored is not None and stored.verdict != PROPOSED:
            rows.append(
                Row(
                    subject=SUBJECT,
                    key=key,
                    name=stored.name,
                    verdict=Verdict(stored.verdict),
                    confidence=1.0 if stored.is_confirmed else 0.0,
                    source="hand",
                    routes=routes,
                    impact=item.indexes.total(),
                )
            )
            continue

        if stored is not None:
            routes = (
                Route(
                    origin="hand",
                    strength=Strength.STRONG,
                    name=stored.name,
                    evidence=stored.evidence,
                ),
                *routes,
            )
        judged = judge(list(routes))
        rows.append(
            Row(
                subject=SUBJECT,
                key=key,
                name=judged.name,
                verdict=judged.verdict,
                confidence=judged.confidence,
                source=judged.source,
                routes=routes,
                tried=("corpus",) if judged.verdict is Verdict.UNREACHABLE else (),
                impact=item.indexes.total(),
                contested=judged.contested,
            )
        )
    return rows
