"""Every shipped table no repository reads, and what could be said about it.

136 of 310 on 1.20c. The maintainer's ask was for a proposed repository where the
row cannot be inferred -- and a proposed repository is a proposal like any other,
so it carries a verdict and its evidence and it is not generated into ``repos/``.

**One route reaches these and it is narrow: a named logic rule that reads the
table.** The rule's name is the developer's own word for what the table is for,
which is the same evidence kind that names a ragged section index. Measured on
1.20c, the deciphered corpus reads **84 distinct table names**, 76 of which reach
a repository and **8 of which reach none** -- those 8 are tables the game's own
logic uses and nothing models, and they are the only rows in this subject with
anything behind them.

**A width match is not a route.** *"This table looks like a `TieredUpgrade`"* is
six columns matching six columns, and nine models read six columns. It is
recorded in ``tried`` so a later round can see it was looked at and refused,
which is the difference between a ceiling and a silence.

**The row count is not a route either**, for the same reason 127 asset families
matching a table's size meant nothing.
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
from idleonwikibot.core.tools.reports.unread_sections import Unread

SUBJECT = "unread table"

#: A read of a shipped table in a deciphered rule, at any index or none.
_TABLE_READ = re.compile(r"\bCustomLists\.(\w+)")


def readers(rules: dict[str, str]) -> dict[str, list[str]]:
    """Which named rules read each shipped table.

    Args:
        rules: Rule name to its deciphered formula.

    Returns:
        Table name to the rules that read it, sorted, shortest name first --
        the same preference the index atlas uses, because a short rule name is
        usually the specific one.
    """
    found: dict[str, set[str]] = {}
    for name, formula in rules.items():
        for table in {m.group(1) for m in _TABLE_READ.finditer(formula)}:
            found.setdefault(table, set()).add(name)
    return {table: sorted(names, key=len) for table, names in found.items()}


def collect(found: Iterable[Unread], by_rule: dict[str, list[str]]) -> list[Row]:
    """Every unread table, judged.

    Args:
        found: What `unread_sections.gather` found.
        by_rule: Table name to the rules that read it, from :func:`readers`.
    """
    rows: list[Row] = []
    for table in found:
        rules = by_rule.get(table.name, [])
        routes: list[Route] = []
        tried: list[str] = []
        if rules:
            listed = ", ".join(f"`{name}`" for name in rules[:3])
            routes.append(
                Route(
                    origin="rule",
                    strength=Strength.STRONG,
                    name=rules[0].split(".", 1)[0],
                    evidence=f"read by the deciphered rule{'s' if len(rules) > 1 else ''}"
                    f" {listed}, and by no repository",
                )
            )
        else:
            tried.append("rule")
        if table.same_width_as:
            tried.append("width")
        if not table.widths:
            tried.append("shape")

        judged = judge(routes)
        rows.append(
            Row(
                subject=SUBJECT,
                key=table.name,
                name=judged.name,
                verdict=judged.verdict,
                confidence=judged.confidence,
                source=judged.source,
                routes=tuple(routes),
                tried=tuple(tried) if judged.verdict is Verdict.UNREACHABLE else (),
                impact=len(rules),
                note=f"{table.rows} rows"
                + (f", same width as {', '.join(table.same_width_as[:3])}"
                   if table.same_width_as else ""),
            )
        )
    return rows
