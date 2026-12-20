"""The logic pages of a patch: one rule line per changed rule."""

from __future__ import annotations

from idleonwikibot.core.diff.changelog.common import PAGE_LIMIT
from idleonwikibot.core.diff.changelog.pages import EditLine, Page, RuleLine
from idleonwikibot.core.diff.logic import LogicDiff, RuleChange
from idleonwikibot.core.diff.term_runs import NOT_ISOLATED
from idleonwikibot.core.diff.whole import flatten

# ----------------------------------------------------------------------
# the logic side


def _rule_line(change: RuleChange) -> RuleLine:
    """One changed rule: the marked rule, and the term lines where there are any.

    **The rule is printed either way.** Printing it only where the term matcher
    cut through leaves the reader who most needs to see where a change sits --
    on a rule with a clean bullet saying it happened nine times -- the one who
    never gets the rule.

    A rule the term matcher cut through still gets no bullets. Printing the good
    ones beside a broken one would report the same change twice, and printing
    the broken one is what the bracket-balance gate exists to stop.
    """
    rows = change.marked()
    readable = change.readable()
    if readable is None:
        return RuleLine(kind="changed", name=change.rule, rule=rows, why=NOT_ISOLATED)
    places = change.occurrences()
    return RuleLine(
        kind="changed",
        name=change.rule,
        rule=rows,
        edits=tuple(
            EditLine(
                kind=edit.kind,
                reading=edit.read(),
                maths=edit.maths,
                beneath=edit.beneath,
                # 0 where the marking has no run that is this fragment. Left at
                # 0 rather than filled from `TermEdit.repeats`: the two are
                # different decompositions of one change, and a count taken from
                # the one a reader cannot see, under a rule they can, is a
                # number nothing on the page supports.
                places=places.get(flatten(edit.after or edit.before), 0),
            )
            for edit in readable
        ),
    )


def logic_pages(diff: LogicDiff, limit: int | None = PAGE_LIMIT) -> list[Page]:
    """A page per logic function, including the ones that arrived or vanished.

    A wholly new function gets a page listing its rules rather than a line on
    the index. Its rules are named and not printed: a rule that did not exist
    before has no before-and-after, and the rule browser is where a body is
    read.
    """
    found: list[Page] = []
    for whole, state in ((diff.added_functions, "added"),
                         (diff.removed_functions, "removed")):
        for entire in whole:
            named = [
                RuleLine(kind=state, name=name.partition(".")[2])
                for name in entire.names[:limit]
            ]
            found.append(
                Page(
                    kind="logic",
                    slug=entire.name,
                    title=entire.name,
                    state=state,
                    added=entire.rules if state == "added" else 0,
                    removed=entire.rules if state == "removed" else 0,
                    rules=named,
                    more=max(0, entire.rules - len(named)),
                )
            )

    by_function: dict[str, list[RuleLine]] = {}
    counts: dict[str, list[int]] = {}
    for name in diff.added:
        function, _, rule = name.partition(".")
        by_function.setdefault(function, []).append(RuleLine("added", rule))
        counts.setdefault(function, [0, 0, 0])[0] += 1
    for name in diff.removed:
        function, _, rule = name.partition(".")
        by_function.setdefault(function, []).append(RuleLine("removed", rule))
        counts.setdefault(function, [0, 0, 0])[1] += 1
    for change in diff.changed:
        by_function.setdefault(change.function, []).append(_rule_line(change))
        counts.setdefault(change.function, [0, 0, 0])[2] += 1

    for function in sorted(by_function):
        rules = by_function[function]
        added, removed, changed = counts[function]
        found.append(
            Page(
                kind="logic",
                slug=function,
                title=function,
                added=added,
                removed=removed,
                changed=changed,
                rules=rules[:limit],
                more=0 if limit is None else max(0, len(rules) - limit),
            )
        )
    return found
