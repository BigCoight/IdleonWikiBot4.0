"""Every `_customBlock_` function, and whether its rules can be named at all.

The deciphered corpus is built from functions that **dispatch on a string key**:
``if ("BellCosts" == e)`` gives the branch a name the developer wrote. A function
without one has exactly one anonymous body, so there is nothing to call its rules
even though the function's own name is perfectly legible.

**Measured on 1.20c, and the split is the finding this subject exists to
report:**

===== ==================================================================== ===
 56   dispatch on a string key -- these *are* the corpus's logic functions
149   take their arguments straight, with no key for the dispatcher to see
 32   take no arguments at all, and **every one is a data function**: they
      are the shipped tables, which the extractor already reads as sections
===== ==================================================================== ===

So "179 of 236 not covered" is true and misleading: a third of the shortfall is
not logic at all, and modelling it as a naming gap would put 32 tables in a
review queue that has nothing to ask about them.

**The remaining 148 are `unreachable` and it is not close.** The compiler left no
key, so no route this project has can name their branches. The harness (Task 38)
can *run* them -- 237 rule functions against the corpus's 57 -- which answers what
they compute and never what to call it. Recorded, so nobody spends a round on it
again.
"""

from __future__ import annotations

from collections.abc import Iterable

from idleonwikibot.core.extract.locate import find_definitions, parse
from idleonwikibot.core.logic.dispatch import branches_of
from idleonwikibot.core.naming.verdicts import Row, Verdict

SUBJECT = "dispatch function"

_PREFIX = "_customBlock_"


def collect(source: bytes, covered: Iterable[str]) -> list[Row]:
    """Every `_customBlock_` function, judged on whether its rules have names.

    Args:
        source: The game bundle, as bytes.
        covered: Logic function names the deciphered corpus holds, short form.
    """
    known = set(covered)
    tree = parse(source)
    rows: list[Row] = []
    seen: set[str] = set()
    for definition in find_definitions(tree):
        if not definition.name.startswith(_PREFIX):
            continue
        short = definition.name.removeprefix(_PREFIX)
        if short in seen:
            # One name is defined twice in the bundle. Counted once: the
            # question is about the name, and the second definition does not
            # make it a second question.
            continue
        seen.add(short)

        if short in known:
            branches = branches_of(definition, source)
            rows.append(
                Row(
                    subject=SUBJECT,
                    key=short,
                    name=short,
                    verdict=Verdict.CONFIRMED,
                    confidence=1.0,
                    source="dispatch",
                    impact=len(branches),
                    note=f"{len(branches)} branches, each named by the game itself",
                )
            )
            continue

        if definition.is_data_function:
            rows.append(
                Row(
                    subject=SUBJECT,
                    key=short,
                    name=None,
                    verdict=Verdict.UNREACHABLE,
                    confidence=0.0,
                    source="",
                    tried=("dispatch",),
                    note="a data function: it ships a table and computes nothing, "
                    "so the extractor already reads it as a section and there is "
                    "no rule here to name",
                )
            )
            continue

        rows.append(
            Row(
                subject=SUBJECT,
                key=short,
                name=None,
                verdict=Verdict.UNREACHABLE,
                confidence=0.0,
                source="",
                tried=("dispatch", "harness"),
                impact=len(definition.parameters),
                note="takes its arguments straight, so the compiler left no key "
                "and the body is one anonymous rule; the harness can run it and "
                "cannot name it",
            )
        )
    return rows
