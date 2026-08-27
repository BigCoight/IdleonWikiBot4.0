"""A patch as pages a person reads, one per thing that changed.

:mod:`diff.data` and :mod:`diff.logic` answer *what moved*; this answers *what
changed*, which is a different question and wants a different shape. The
reference is the wiki's own patch pages -- ``Changelog/1.19/Items`` -- a page
per subject, a row per thing, the detail indented under the thing it belongs to,
rather than the flat field paths a comparison naturally produces.

**A page per repository and a page per logic function**, including the ones that
arrived or vanished whole. A patch that adds a function of 63 rules or a
repository of 400 rows is making its largest single statement, and one line on
an index is the wrong amount of room for it.

Three things happen here and nowhere else:

* **Rows are named.** ``A0`` becomes *Green Mushroom Card*, with the id kept
  beside it so it can still be looked up.
* **Rows keep the game's order.** The comparison sorts its keys, which puts
  ``A0, A1, A10, A11`` in that order. The export is already in the order the
  game keeps its rows in, and that is the order a reader is following.
* **Fields are labelled and ordered by the model**, through
  :mod:`diff.presentation`.

**A page is structure, not text.** Decision 44 says the changelog must stay
renderable outside the app, and the way to keep that true is for the thing being
rendered to know nothing about how. So this builds pages and three thin
renderers read them: plain text for the terminal, markdown for the written
document, and the app's templates for HTML. A model that declared its own
wikitext -- 3.0's ``writeWiki``, which returned ``|key=value`` -- could not have
served the other two, which is why that half did not come across with the rest.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any

from idleonwikibot.diff.data import MISSING, ExportDiff, RepoDiff
from idleonwikibot.diff.logic import NOT_ISOLATED, LogicDiff, RuleChange
from idleonwikibot.diff.presentation import RowStyle, style_for
from idleonwikibot.diff.whole import MarkedLine

#: How much of one value is shown before it is cut. A description field runs to
#: a paragraph, and a changelog that wraps is a changelog nobody finishes.
VALUE_LIMIT = 70

#: What a value that is not there on one side is shown as.
ABSENT = "--"

#: And what a *field* one capture does not have at all is shown as. Not the
#: same thing as an empty value, and the difference is the point: one is the
#: game, the other is this project's models moving between two captures.
NO_FIELD = "(no such field)"

#: Rows or rules listed on one page before the rest become a count. Generous,
#: because the point of splitting a patch into pages is that any one of them
#: can afford to be complete.
PAGE_LIMIT = 400


@dataclass(frozen=True, slots=True)
class FieldLine:
    """One field of one row, before and after."""

    label: str
    before: str
    after: str


@dataclass(frozen=True, slots=True)
class RowLine:
    """One row that a patch added, removed, or changed."""

    #: ``added``, ``removed`` or ``changed``.
    kind: str
    #: The name the game gives this row, where it gives one.
    title: str
    #: The internal id, which is what the export is keyed on.
    key: str
    fields: tuple[FieldLine, ...] = ()
    #: Fields the model asked a changelog to leave out, which changed anyway.
    #: Counted rather than dropped: a change nobody can see is not a change
    #: anyone can disagree with.
    hidden: int = 0
    #: True when every difference on this row is a field one capture has and
    #: the other has not -- this project's models moving, not the game.
    shape_only: bool = False

    @property
    def heading(self) -> str:
        """The row, named and identified. Both, when they differ."""
        if self.title and self.title != self.key:
            return f"{self.title}  ({self.key})"
        return self.key


@dataclass(frozen=True, slots=True)
class EditLine:
    """One change inside one rule: what it says, and the maths behind it."""

    kind: str
    #: None when the fragment has no settled reading -- see :mod:`diff.reading`.
    reading: str | None
    maths: str


@dataclass(frozen=True, slots=True)
class RuleLine:
    """One rule a patch added, removed or changed."""

    #: ``added``, ``removed`` or ``changed``.
    kind: str
    #: The rule's own name, without the function it lives in.
    name: str
    edits: tuple[EditLine, ...] = ()
    #: The whole rule, marked, for a change the term matcher could not isolate.
    #: Empty for every rule whose edits are whole terms, and when it is filled
    #: ``edits`` is empty -- the two are alternatives, not a rule shown twice.
    whole: tuple[MarkedLine, ...] = ()
    #: Why the rule is shown whole. Carried on the structure rather than left to
    #: each renderer, because it is content: it is the sentence that stops the
    #: block reading as though the rule itself had been rewritten.
    why: str = ""


@dataclass
class Page:
    """One page of a changelog, and enough of a summary to index it.

    ``kind`` and ``slug`` together are the address. Rows and rules are separate
    fields rather than one list because they are different things with different
    columns, and a page is only ever one or the other.
    """

    kind: str
    slug: str
    title: str
    category: str = ""
    #: ``changed``, or ``added``/``removed`` when the whole thing is new or gone.
    state: str = "changed"
    added: int = 0
    removed: int = 0
    changed: int = 0
    rows: list[RowLine] = field(default_factory=list)
    rules: list[RuleLine] = field(default_factory=list)
    #: Entries the page limit cut off, so the arithmetic still closes.
    more: int = 0
    #: Rows whose every difference is a field one capture has and the other has
    #: not. Said out loud on the summary line, because otherwise a build that
    #: added a field to a model reads as a patch that changed every row.
    shape_only: int = 0

    @property
    def summary(self) -> str:
        if self.state != "changed":
            total = self.added or self.removed
            what = "rows" if self.kind == "data" else "rules"
            return f"{self.state} whole, {total} {what}"
        parts = [
            f"{count} {word}"
            for count, word in (
                (self.added, "added"),
                (self.removed, "removed"),
                (self.changed, "changed"),
            )
            if count
        ]
        said = ", ".join(parts) or "no change"
        if self.shape_only:
            said += (
                f" ({self.shape_only} of them only in fields these two captures "
                f"did not both have)"
            )
        return said

    @property
    def entries(self) -> int:
        return len(self.rows) + len(self.rules)


@dataclass
class PatchPages:
    """Every page of one patch, and what the index needs to list them."""

    old_version: str
    new_version: str
    data: list[Page] = field(default_factory=list)
    logic: list[Page] = field(default_factory=list)
    #: Repositories the data comparison looked at, changed or not.
    repositories: int = 0
    #: Rules the logic comparison found unchanged.
    unchanged_rules: int = 0
    #: Rule changes with a settled reading, those without, and those inside a
    #: rule shown whole. The three add up to every term change the patch made.
    read: int = 0
    raw: int = 0
    whole: int = 0

    @property
    def pages(self) -> list[Page]:
        return self.data + self.logic

    def find(self, kind: str, slug: str) -> Page | None:
        return next(
            (one for one in self.pages if one.kind == kind and one.slug == slug), None
        )


# ----------------------------------------------------------------------
# the data side


def _short(value: Any) -> str:
    if value is MISSING:
        return NO_FIELD
    if value is None:
        return ABSENT
    text = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)
    text = " ".join(text.split())
    return text if len(text) <= VALUE_LIMIT else text[: VALUE_LIMIT - 1] + "…"


def _row_lines(repo: RepoDiff, style: RowStyle) -> list[RowLine]:
    """One repository's rows, in the game's order.

    All of them. Trimming to a page limit is the caller's, so that a count taken
    over these -- how many rows differ only in their shape, say -- is a count
    over the patch rather than over the first screenful of it.

    Added, removed and changed rows are interleaved rather than listed in three
    blocks, because the game's order is what a reader is following and three
    passes down the same table is three chances to lose their place.
    """
    added, removed = set(repo.added), set(repo.removed)
    changed = {row.key: row for row in repo.changed}
    found: list[RowLine] = []
    for key in repo.order:
        if key in added:
            kind = "added"
        elif key in removed:
            kind = "removed"
        elif key in changed:
            kind = "changed"
        else:
            continue
        row = changed.get(key)
        shown = [
            change
            for change in (row.fields if row is not None else ())
            if change.field not in style.hidden
        ]
        hidden = (len(row.fields) if row is not None else 0) - len(shown)
        # Sorted on the field's exported key, which is what the model's
        # declaration order is in. Sorting on the label instead would order the
        # report alphabetically by an English word, which is nobody's layout.
        shown.sort(key=lambda change: style.rank(change.field))
        lines = [
            FieldLine(
                label=style.label(change.field),
                before=_short(change.before),
                after=_short(change.after),
            )
            for change in shown
        ]
        shape_only = bool(shown) and all(change.shape_only for change in shown)
        found.append(
            RowLine(
                kind=kind,
                title=repo.titles.get(key, ""),
                key=key,
                fields=tuple(lines),
                hidden=hidden,
                shape_only=shape_only,
            )
        )
    return found


def data_pages(diff: ExportDiff, limit: int = PAGE_LIMIT) -> list[Page]:
    """A page per repository that a patch touched."""
    found = []
    for repo in diff.touched:
        style = style_for(repo.name, repo.category)
        rows = _row_lines(repo, style)
        state = "changed"
        if repo.only_in:
            state = "added" if repo.only_in == diff.new_version else "removed"
        found.append(
            Page(
                kind="data",
                slug=repo.name,
                title=style.title,
                category=repo.category,
                state=state,
                added=len(repo.added),
                removed=len(repo.removed),
                changed=len(repo.changed),
                rows=rows[:limit],
                more=max(0, len(rows) - limit),
                shape_only=sum(1 for row in rows if row.shape_only),
            )
        )
    return found


# ----------------------------------------------------------------------
# the logic side


def _rule_line(change: RuleChange) -> RuleLine:
    """One changed rule: its term lines, or the whole rule when they broke.

    A rule the term matcher cut through gets no term lines at all. Printing the
    good ones beside the whole rule would report the same change twice, and
    printing the broken one is what this exists to stop.
    """
    if not change.isolated():
        return RuleLine(
            kind="changed",
            name=change.rule,
            whole=change.marked(),
            why=NOT_ISOLATED,
        )
    return RuleLine(
        kind="changed",
        name=change.rule,
        edits=tuple(
            EditLine(kind=edit.kind, reading=edit.read(), maths=edit.maths)
            for edit in change.edits()
        ),
    )


def logic_pages(diff: LogicDiff, limit: int = PAGE_LIMIT) -> list[Page]:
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
                more=max(0, len(rules) - limit),
            )
        )
    return found


def build(
    data: ExportDiff | None,
    logic: LogicDiff | None,
    old_version: str,
    new_version: str,
    limit: int = PAGE_LIMIT,
) -> PatchPages:
    """Every page of one patch.

    Either comparison may be missing -- a capture that never held the artefact
    cannot answer -- and a missing one contributes no pages rather than an empty
    one. A page that exists says something changed.
    """
    pages = PatchPages(old_version=old_version, new_version=new_version)
    if data is not None:
        pages.data = data_pages(data, limit)
        pages.repositories = len(data.repos)
    if logic is not None:
        pages.logic = logic_pages(logic, limit)
        pages.unchanged_rules = logic.unchanged
        tally = logic.readings()
        pages.read, pages.raw, pages.whole = tally.read, tally.raw, tally.whole
    return pages
