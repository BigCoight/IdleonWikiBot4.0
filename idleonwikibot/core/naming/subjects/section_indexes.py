"""Every entry of a ragged shipped section, with a verdict on each.

A section whose rows are different widths has no header, so ``HolesInfo[42]`` is
a number. The game reads the same entry somewhere and that code has a name, which
is the whole of the evidence available: three strengths of it, already settled by
`core.tools.reports.index_atlas` and reused here rather than re-derived.

**The confirmed set for this subject is not empty**, unlike every other. 153
entries bind today, because a section index has been nameable since the atlas
existed and somebody has been doing it. Those are the rows the coverage figures
are measured against.

**A label claiming more than one slot of its section is not a name.** One rule
reading five entries lands its name on all five, reads as a name for each and
identifies none; `shared_index_names` finds those, the annotator leaves them
bare, and here they are ``unreachable`` with ``shared-label`` in ``tried``.
"""

from __future__ import annotations

import re
from collections.abc import Iterable

from idleonwikibot.core.naming.verdicts import (
    Route,
    Row,
    Strength,
    Verdict,
    judge,
)
from idleonwikibot.core.tools.reports.index_atlas import Entry
from idleonwikibot.repos._core.overrides import CONFIRMED, load, shared_index_names

SUBJECT = "section index"

#: A read of a shipped table in a deciphered rule. `save.` is excluded because a
#: save container sharing a table's name is a coincidence of names, and naming
#: a slot from the table puts confident wrong labels on 13 of 14.
_TABLE_READ = re.compile(r"(?<!save\.)\b(\w+)\[(\d+)\]")


def corpus_reads(formulas: Iterable[str]) -> dict[tuple[str, int], int]:
    """How many deciphered rules read each shipped-table entry."""
    counted: dict[tuple[str, int], int] = {}
    for formula in formulas:
        for section, index in {
            (m.group(1), int(m.group(2))) for m in _TABLE_READ.finditer(formula)
        }:
            key = (section, index)
            counted[key] = counted.get(key, 0) + 1
    return counted


def _recorded() -> dict[tuple[str, int], dict[str, str]]:
    """What the hand store already says, keyed by section and index.

    Read straight off the file rather than through `section_index_names`, which
    drops anything a person turned down. A rejected entry has to reach this
    table as a `rejected` row: that is what stops the next round proposing the
    same name again.
    """
    found: dict[tuple[str, int], dict[str, str]] = {}
    for entry in load("section_indexes").get("entry", []):
        found[(str(entry["section"]), int(entry["index"]))] = {
            "name": str(entry["name"]),
            "evidence": str(entry.get("evidence", "")),
            "verdict": str(entry.get("verdict", CONFIRMED)),
        }
    return found


def _routes(entry: Entry) -> tuple[list[Route], list[str]]:
    """The automatic evidence for one entry, and which routes found nothing.

    The two are exclusive by construction: a rule that reads the entry names it,
    and the functions around it are only worth listing where no rule does.
    """
    routes: list[Route] = []
    tried: list[str] = []
    if entry.rules:
        rule = sorted(entry.rules, key=len)[0]
        routes.append(
            Route(
                origin="rule",
                strength=Strength.STRONG,
                name=rule.split(".", 1)[-1],
                evidence=f"read by the named rule `{rule}`",
            )
        )
    else:
        tried.append("rule")
    if not entry.rules and entry.functions:
        listed = ", ".join(f"`{name}`" for name in sorted(entry.functions)[:3])
        routes.append(
            Route(
                origin="function",
                strength=Strength.WEAK,
                name=None,
                evidence=f"read only inside {listed}",
            )
        )
    elif not entry.functions:
        tried.append("function")
    return routes, tried


def _hand_route(stored: dict[str, str]) -> Route:
    """Somebody's word, whether they worked it out or accepted a proposal.

    ``content`` is the third evidence kind and the only one no automatic route
    can produce: it says the entry names itself, which needs a person to have
    looked at it.
    """
    return Route(
        origin=stored["evidence"] or "stored",
        strength=Strength.STRONG,
        name=stored["name"],
        evidence=f"written down by hand, evidence `{stored['evidence']}`",
    )


def _stored_row(
    key: str,
    stored: dict[str, str],
    routes: tuple[Route, ...],
    *,
    shared_label: bool,
    impact: int,
) -> Row:
    """The row for an entry the hand store already answers for.

    A shared label is not a name: it is on the row and it names five rows, so it
    names none of them. Not printed, and not counted as coverage.
    """
    if shared_label:
        return Row(
            subject=SUBJECT,
            key=key,
            name=stored["name"],
            verdict=Verdict.UNREACHABLE,
            confidence=0.0,
            source="",
            routes=routes,
            tried=("shared-label",),
            impact=impact,
            note="the label claims more than one entry of this section",
        )
    verdict = Verdict(stored["verdict"])
    return Row(
        subject=SUBJECT,
        key=key,
        name=stored["name"],
        verdict=verdict,
        confidence=1.0 if verdict is Verdict.CONFIRMED else 0.0,
        source=stored["evidence"] or "stored",
        routes=routes,
        impact=impact,
    )


def _judged_row(
    key: str, routes: tuple[Route, ...], tried: list[str], impact: int
) -> Row:
    """The row for an entry nobody has answered for, judged on its routes."""
    judged = judge(list(routes))
    return Row(
        subject=SUBJECT,
        key=key,
        name=judged.name,
        verdict=judged.verdict,
        confidence=judged.confidence,
        source=judged.source,
        routes=routes,
        tried=tuple(tried) if judged.verdict is Verdict.UNREACHABLE else (),
        impact=impact,
        contested=judged.contested,
    )


def collect(entries: dict[tuple[str, int], Entry], formulas: Iterable[str]) -> list[Row]:
    """Every referenced section index, judged.

    Args:
        entries: What `index_atlas.build` found -- every ``.h.<Section>[<n>]``
            in the bundle, with the rules and functions that read it.
        formulas: The deciphered rules' text, for the impact count.
    """
    recorded = _recorded()
    shared = shared_index_names()
    impact = corpus_reads(formulas)
    rows: list[Row] = []

    for (section, index), entry in sorted(entries.items()):
        key = f"{section}[{index}]"
        reads = impact.get((section, index), 0)
        routes, tried = _routes(entry)
        stored = recorded.get((section, index))
        if stored is None:
            rows.append(_judged_row(key, tuple(routes), tried, reads))
            continue
        rows.append(
            _stored_row(
                key,
                stored,
                (_hand_route(stored), *routes),
                shared_label=(section, stored["name"]) in shared,
                impact=reads,
            )
        )
    return rows
