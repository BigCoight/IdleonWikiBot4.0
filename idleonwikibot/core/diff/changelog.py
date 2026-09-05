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
  beside it so it can still be looked up. Which field carries the name is the
  model's to declare -- see ``Meta.title`` -- because thirty repositories are
  keyed by a bare number and eight of those ship a name.
* **Rows keep the game's order.** The comparison sorts its keys, which puts
  ``A0, A1, A10, A11`` in that order. The export is already in the order the
  game keeps its rows in, and that is the order a reader is following.
* **Fields are labelled and ordered by the model**, through
  :mod:`diff.presentation`.

**A change is carried, not announced.** Three ways of announcing one without
carrying it were found by reading the output and are fixed here:

* A row a patch *added* showed an empty line -- 387 of them across 1.19 to
  1.20. "Something appeared" is the one thing a reader could already see from
  the count, so a new row now shows its fields, the same ones a changed row
  would show. Fields it has no value for are left out and counted: a new card's
  empty slots are not what a reader came for.
* A **long value** was cut to its first 70 characters on both sides, so a list
  that changed at element 40 printed the same prefix twice. A list now says
  which element moved, a nested object names the field inside it that moved,
  and a long string is windowed around the change instead of from the start.
* A row keyed by a **number** was headed by the number, with its own name in
  the row underneath.

**A page is structure, not text.** The changelog stays renderable outside the
app, and the way to keep that true is for the thing being rendered to know
nothing about how. So this builds pages and three thin
renderers read them: plain text for the terminal, markdown for the written
document, and the app's templates for HTML. A model that declared its own
wikitext -- a ``writeWiki`` returning ``|key=value`` -- can serve only one of
the three.
"""

from __future__ import annotations

import json
from collections import Counter
from collections.abc import Sequence
from dataclasses import dataclass, field, replace
from difflib import SequenceMatcher
from typing import Any

from idleonwikibot.core.diff.data import MISSING, ExportDiff, RepoDiff
from idleonwikibot.core.diff.logic import (
    NOT_ISOLATED,
    LogicDiff,
    RuleChange,
    said,
)
from idleonwikibot.core.diff.presentation import RowStyle, style_for, words
from idleonwikibot.core.diff.subjects import (
    UNRESOLVED,
    Names,
    Subject,
    SubjectKind,
    said_of,
)
from idleonwikibot.core.diff.whole import MarkedRow, flatten

# Reached across for deliberately. `values` is where this project decides how
# a number is written, and one rule written twice is two rules. `reading` is the
# changelog's half of it: positional while that is still the shorter truth, and
# a power of ten past the point where a double stops holding every digit.
from idleonwikibot.core.wiki.values import reading

#: How much of one value is shown before it is cut. A description field runs to
#: a paragraph, and a changelog that wraps is a changelog nobody finishes.
VALUE_LIMIT = 70

#: Characters of run-up kept before the first difference when a long value is
#: windowed. Enough for a word or two of context to place the change.
AROUND = 12

#: How many containers deep a value is opened before what is left is printed
#: as it stands. Four path segments: the field, a key inside its value, an
#: element of a list, and that element's own field --
#: `Drops -> Drops [3] -> Item`.
#:
#: **Measured before it was chosen**, over every changed field of four
#: adjacent capture pairs -- 6,570 of them: **6,532 are scalars**, 5 are one
#: container deep, 31 are two, and **2 reach three and nothing goes further**.
#: Both of the two are `EnemyRepo.drops`, a monster's drop table: an object
#: holding a list of drops, each of them an object.
#:
#: So this opens everything the archive holds and refuses the level below it.
#: A container still unopened at the cap keeps its own line and is printed as
#: the value it is. **The alternative is a wall**: arbitrary structure expanded
#: to its leaves turns one changed row into a page, and a changelog nobody
#: finishes reports nothing.
VALUE_DEPTH = 3

#: What separates a field from a field inside it. `Card data -> Display name`.
PATH = " → "

#: What a value that is not there on one side is shown as.
ABSENT = "--"

#: What the game writes in a text column it has nothing to put in. It is the
#: game's space, so a column holding one and nothing else holds no answer --
#: `Special type | _` was written on every enemy that has no special type.
NOTHING = "_"

#: The field every model gives the game's own id for a thing. **Never written on
#: a page.** It is an address rather than a fact: where it is the row's key the
#: heading already carries it, and where it is not, the same object carries the
#: name a reader knows. `GrasslandaTown` under a heading that says Blunder Hills
#: tells a reader nothing they can act on.
INTERNAL_NAME = "internalName"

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
    """One field of one row, before and after.

    ``note`` marks a line that is a remark about the field rather than a value
    of it -- how many more elements of a list changed than are listed. It reads
    as a sentence in every renderer instead of being pushed through the
    before-and-after columns, which produced `7 more elements changed:  -> `.
    """

    label: str
    before: str
    after: str
    note: bool = False
    #: The element's own fields, where this line covers a container that one
    #: side has and the other has not. A drop a patch added is a whole object
    #: on one side and nothing on the other, and cut to :data:`VALUE_LIMIT` it
    #: comes out severed mid-key. Its fields are what a reader came for, so
    #: they travel with the line and a renderer draws what it has room for.
    inside: tuple[FieldLine, ...] = ()
    #: True where this line's label is the **name of a thing** rather than a
    #: field's own label -- a talent inside a tab, a grant inside a bonus. Such
    #: a line keeps its own line whatever is under it: it is a heading a reader
    #: navigates by, and a renderer that can draw the thing draws it there.
    named: bool = False
    #: What sort of thing :attr:`label` names, where the held model says. Set
    #: only alongside :attr:`named`, because it is the *name* this describes and
    #: a field's own label names nothing. A wiki page turns it into the template
    #: for that kind; a terminal has no way to draw one and writes the name.
    drawn: SubjectKind | None = None
    #: What each side's sentence is *about*, where the value said itself in one
    #: sentence. Carried whole and apart from the sentence, so a renderer that
    #: can draw a subject -- a wiki page, with the template for its kind -- puts
    #: the drawing where it belongs without parsing the sentence back apart.
    #:
    #: **One per side, because a change can be a change of subject**: a drop
    #: whose item moved from a hat to a nametag names a different thing either
    #: side of the arrow, and drawing one of them twice would report a change
    #: that did not happen.
    subject: tuple[Subject | None, Subject | None] = (None, None)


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
    #: What sort of thing this row is -- `Pendant`, `Card` -- from the model's
    #: ``Meta.kind``. Empty where the model declares none, and a renderer that
    #: groups by it puts those rows under the repository's own heading.
    group: str = ""

    @property
    def heading(self) -> str:
        """The row, named and identified. Both, when they differ."""
        if self.title and self.title != self.key:
            return f"{self.title}  ({self.key})"
        return self.key

    @property
    def groups(self) -> tuple[tuple[str, tuple[FieldLine, ...]], ...]:
        """This row's fields under the first segment of their own paths.

        `Ancientfish` changed in `Details`, `Drops` and `Map data`, and its
        twelve field lines all begin with one of those three words. Reading
        the same word twelve times is reading the label instead of the value,
        so the word goes up once and the lines under it keep the rest.

        A field with no path keeps its whole label and groups under `""`,
        which a renderer draws with no heading: it is a field of the row
        itself rather than a field inside one of the row's values.

        The grouping is the path, so it is content and not layout -- what a
        field is called and what it sits inside are the same fact. Order is
        the order the fields came in, which is the model's declaration order.
        """
        found: dict[str, list[FieldLine]] = {}
        for one in self.fields:
            head, sep, rest = one.label.partition(PATH)
            where = head if sep else ""
            found.setdefault(where, []).append(
                replace(one, label=rest) if sep else one
            )
        return tuple((where, tuple(lines)) for where, lines in found.items())


@dataclass(frozen=True, slots=True)
class EditLine:
    """One change inside one rule: what it says, and the maths behind it."""

    kind: str
    #: None when the fragment has no settled reading -- see :mod:`diff.reading`.
    reading: str | None
    maths: str
    #: One line per read of the game, for a change that is a whole conditional
    #: clause rather than a term. Filled and ``maths`` unused, because a branch
    #: has no one-line maths: `else if t >= 70 then round(...)` is a price tier
    #: carrying three reads, and printing it whole is the wall the one-term bar
    #: exists to remove.
    beneath: tuple[str, ...] = ()
    #: How many places in the rule this fragment sits in, **counted off the
    #: marked rule underneath**. 0 where the marking decomposed the change
    #: differently and no run is this fragment, and then no count is printed at
    #: all: a number a reader cannot check against the marks below it is the
    #: thing this replaced.
    places: int = 0

    @property
    def said(self) -> str:
        """The reading with its place count, or the maths where there is none.

        Assembled here and not in a renderer, through the same
        :func:`logic.said` the terminal rendering of ``logic-diff`` uses. A
        count is content -- it says something about the game -- and three
        renderers each appending their own wording is how they come to
        disagree.
        """
        head = self.reading if self.reading is not None else self.maths
        return said(head, self.places)


@dataclass(frozen=True, slots=True)
class RuleLine:
    """One rule a patch added, removed or changed."""

    #: ``added``, ``removed`` or ``changed``.
    kind: str
    #: The rule's own name, without the function it lives in.
    name: str
    edits: tuple[EditLine, ...] = ()
    #: The whole rule with every changed part marked where it sits. Filled for
    #: **every** changed rule, because it is the address: a bullet cannot say
    #: where without inventing a place, and this means none has to. Empty only
    #: for a rule a patch brought or took away whole, which has no pair to mark.
    rule: tuple[MarkedRow, ...] = ()
    #: Why there are no edit bullets above the rule, when there are none.
    #: Carried on the structure rather than left to each renderer, because it is
    #: content: it is the sentence that stops the block reading as though the
    #: rule itself had been rewritten.
    why: str = ""


#: Rows one shift must cover before it is said once rather than listed. Eleven
#: rows of the same sentence is already a wall, and the one row that really
#: changed sits in the middle of them. A shift covering nine rows is still
#: listed.
SHIFT_LIMIT = 10


@dataclass(frozen=True, slots=True)
class PageNote:
    """Many rows saying one thing, said once and counted.

    Never a row that has gone quiet: the count is on the page and the rows it
    covers are the ones no longer listed. **Anything a changelog does not spell
    out, it says the size of.**
    """

    #: The sentence, already assembled -- a page note is content, and building
    #: it in each renderer is how two renderers come to say different things.
    text: str
    #: Rows it accounts for, so the arithmetic on the summary line closes.
    rows: int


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
    #: Groups of rows that all say one thing, said once above the table. The
    #: rows they cover are not in :attr:`rows`; the note is what stands in for
    #: them, and it carries its own count.
    notes: tuple[PageNote, ...] = ()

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

    @property
    def by_category(self) -> tuple[tuple[str, tuple[Page, ...]], ...]:
        """The data pages under the category each repository declares.

        `RepoDiff.category` is the world tree the repositories are registered
        in -- `Enemies`, `Item`, `Worlds/6` -- and the comparison already comes
        out in it, so this groups rather than sorts and a category keeps the
        place the registry gives it.

        Sixteen repositories changed on 1.20b -> 1.20d across seven categories;
        all 165 changing is what the grouping is for. Logic pages have no
        category: a rule function is not registered in the world tree.
        """
        found: dict[str, list[Page]] = {}
        for one in self.data:
            found.setdefault(one.category, []).append(one)
        return tuple((where, tuple(pages)) for where, pages in found.items())


# ----------------------------------------------------------------------
# the data side


#: Between one numbered element and the next. A middle dot rather than a comma,
#: because the values are often decimals and ``0.28, 0.35`` reads for a moment
#: as one number cut in half.
BETWEEN_ELEMENTS = " \u00b7 "


def _scalars(value: Any) -> bool:
    """Whether a value is a list of things that are each one value.

    A list of objects is a table and is written as one, an entry per element
    with its fields beneath. A list of numbers or names is a sentence.
    """
    return (
        isinstance(value, list)
        and bool(value)
        and not any(isinstance(one, dict | list) for one in value)
    )


def _numbered(elements: list[Any]) -> str:
    """A whole list as one value, its elements numbered from one.

    The position is kept because it is often what an element *means* -- a
    companion's ``chances`` are its five star tiers -- and five bare numbers in
    a row say nothing about which is which. **Numbered from one**: ``[0]`` is an
    array index, and a reader counting through a list starts at the first.

    This is the shape a list takes when a row *has* it. A list that **changed**
    is written an index at a time, because there the index is the news: which
    element moved is the whole of what happened.
    """
    return BETWEEN_ELEMENTS.join(
        f"{at}) {_text(one)}" for at, one in enumerate(elements, start=1)
    )


def _text(value: Any) -> str:
    """One value as a line of text, at whatever length it turns out to be."""
    if value is MISSING:
        return NO_FIELD
    if value is None:
        return ABSENT
    if _scalars(value):
        return _numbered(value)
    if isinstance(value, bool):
        # Before the number check: a bool is an int in Python, and `True`
        # through a number writer is `1`.
        return str(value)
    if isinstance(value, (int, float)):
        # `1e-07` is Python's notation rather than a reading, and
        # `1999999999999999891150461974085632` is the double's rather than the
        # game's -- it wrote `2e33`. Both ends go through one writer.
        return reading(value)
    text = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)
    return " ".join(text.split())


def _short(value: Any, limit: int | None = VALUE_LIMIT) -> str:
    text = _text(value)
    if limit is None or len(text) <= limit:
        return text
    return text[: limit - 1] + "…"


def _windowed(before: Any, after: Any, limit: int | None = VALUE_LIMIT) -> tuple[str, str]:
    """Two long values, cut around where they differ rather than from the start.

    Cutting from the start is what produced two identical 70-character prefixes
    for a list that changed past element ten: the beginning of a forty-element
    list is exactly the part that did not change. Here the common prefix is
    measured first and the window opens :data:`AROUND` characters before it, so
    the difference is on screen by construction.
    """
    was, now = _text(before), _text(after)
    if limit is None or (len(was) <= limit and len(now) <= limit):
        return was, now
    common = 0
    while common < min(len(was), len(now)) and was[common] == now[common]:
        common += 1
    start = max(0, common - AROUND)
    return _cut(was, start, limit), _cut(now, start, limit)


def _cut(text: str, start: int, limit: int | None = VALUE_LIMIT) -> str:
    """One value from ``start``, marked at whichever end was cut off."""
    if limit is None:
        return text
    if len(text) <= limit and not start:
        return text
    head = "…" if start else ""
    body = text[start : start + limit - len(head)]
    tail = "…" if start + len(body) < len(text) else ""
    return f"{head}{body[: limit - len(head) - len(tail)]}{tail}"


@dataclass(frozen=True, slots=True)
class _Within:
    """Which model a value belongs to, and a tally of what went unshown.

    One object rather than two parameters, because every builder below wants
    both and because the count has to be the one the lines were built from.
    Counting again afterwards means writing the rule for what prints twice, and
    two copies of that rule is how a count starts disagreeing with its page.

    ``style`` is None wherever nothing declares what a value is -- an archived
    export naming a model this build no longer has, or a field holding a bare
    container. Nothing is hidden there, which is the safe direction.
    """

    style: RowStyle | None = None
    #: Shared by every ``_Within`` derived from one row, so a field hidden three
    #: levels down still reaches the row's own count.
    tally: Counter[str] = field(default_factory=Counter)
    #: What turns an id into the name a reader knows. Shared the same way, and
    #: :data:`UNRESOLVED` where the build being compared has nothing to ask.
    names: Names = UNRESOLVED
    #: What the row's heading already says -- its name and its key. A field
    #: repeating either of them says nothing, however deep it is: a monster's
    #: `Details` carried its own `Internal name` and `Name` under a heading that
    #: was both.
    heading: frozenset[str] = frozenset()

    def held(self, key: str) -> _Within:
        """The same tally, names and heading, for whatever one field holds."""
        return _Within(
            self.style.within(key) if self.style else None,
            self.tally,
            self.names,
            self.heading,
        )

    def headed(self, value: Any) -> _Within:
        """The same, for the contents of an element its own heading now names.

        A list element headed `Castle Convene` is a heading like any other, so
        the fields that supplied it must not then be written underneath saying
        the same thing. The row's own headings are kept as well: an element sits
        inside a row, and both name it.

        The **values** are added rather than the heading as written, because a
        heading is not always one value: `Green Mushroom (Companion)` is a name
        and the thing that says which one, and the fields under it hold each
        half on its own.
        """
        said = _heading_words(value, self.style) if self.style else frozenset()
        if not said:
            return self
        return _Within(self.style, self.tally, self.names, self.heading | said)

    def repeats_heading(self, value: Any) -> bool:
        """Whether a value says exactly what the row is already headed with."""
        return isinstance(value, str) and value in self.heading

    def lifts(self, key: str) -> bool:
        """Whether the model holding this field wants it written on the row.

        Not a refusal and never counted: every field still reaches the page,
        one heading nearer the top.
        """
        return self.style is not None and key in self.style.lifted

    def skip(self, key: str) -> bool:
        """Whether the model owning this field asks a changelog to leave it out.

        Counts as it refuses, so ``Meta.hide``'s guarantee holds at every depth:
        a field can be left off a page, and cannot be left off silently.
        """
        if self.style is None or key not in self.style.hidden:
            return False
        self.tally["hidden"] += 1
        return True

    @property
    def hidden(self) -> int:
        return self.tally["hidden"]


def _worth_printing(value: Any) -> bool:
    """Whether printing a value on a one-sided row says anything.

    A row that arrived or vanished whole has no comparison to make, so what is
    written is what the row *is* -- and a value the game left at nothing is not
    part of what it is. A null, an empty string, an empty container, a false
    flag and a **zero** all say the same thing: the row has no such property.
    A new nametag was eight lines of ``strength: 0``, ``agility: 0``,
    ``wisdom: 0`` before its two real bonuses.

    **Only on a one-sided row.** A field that really moved to zero is a
    comparison -- ``50 -> 0`` is the whole news of a nerf -- and it goes down
    another path, where both sides are written whatever they are.

    :data:`NOTHING` says nothing for the same reason a zero does: it is the
    game's own empty, and `Special type` wrote it on every enemy that has
    none.
    """
    if isinstance(value, str) and value.strip() == NOTHING:
        return False
    return bool(value)


def _value_lines(
    label: str,
    before: Any,
    after: Any,
    depth: int = 0,
    limit: int | None = VALUE_LIMIT,
    within: _Within | None = None,
) -> list[FieldLine]:
    """One changed field, as the lines it takes to say what changed inside it.

    A field whose value is a container announced its own change without
    carrying it: flattened to one string and cut, a nested object and a long
    list both printed the same prefix on both sides. So the difference is
    looked for *inside* the value -- the field path for an object, the index
    for a list -- and only the leaf that moved is printed.

    Args:
        depth: How many containers have been opened above this one. At
            :data:`VALUE_DEPTH` the value is printed as it stands rather than
            opened further -- see what was measured there.
        limit: How much of one value is shown, or ``None`` for all of it. A
            renderer whose output a person reads on a screen wants a limit; one
            writing a page wants the value, because an elision on a page is a
            value that looks like a value and is not one.
        within: The style of the model this value belongs to, so that model's
            own ``Meta.hide`` reaches the fields inside it. Absent where nothing
            declares what the value is, and then nothing is hidden.
    """
    here = within or _Within()
    said = _said_pair(label, before, after, here)
    if said is not None:
        return [said]
    if depth < VALUE_DEPTH:
        if isinstance(before, dict) and isinstance(after, dict):
            return _held(label, _inside(before, after, depth, limit, here))
        if isinstance(before, list) and isinstance(after, list):
            return _held(label, _elements(before, after, depth, limit, here))
    was, now = _windowed(before, after, limit)
    return [
        FieldLine(
            label=label,
            before=was,
            after=now,
            inside=_one_sided(label, before, after, limit, here),
        )
    ]


def _said_pair(
    label: str, before: Any, after: Any, within: _Within
) -> FieldLine | None:
    """A value that says itself in one sentence, as that sentence on both sides.

    Where a model has a sentence, comparing two of them is comparing the two
    sentences: ``1100000x Coins (0.5)`` against ``2500000000x Coins (0.5)`` is
    the whole change. Taken apart instead it is four lines each and a report of
    the two that moved, which says the same thing at four times the length and
    without the other two for context.

    Returns None where neither side has a sentence, which is every value whose
    model has not got one.
    """
    model = within.style.model if within.style else None
    was = said_of(model, before, within.names)
    now = said_of(model, after, within.names)
    if was is None and now is None:
        return None
    return FieldLine(
        label=label,
        before=was.said if was else ABSENT,
        after=now.said if now else ABSENT,
        subject=(was, now),
    )


def _one_sided(
    label: str,
    before: Any,
    after: Any,
    limit: int | None = VALUE_LIMIT,
    within: _Within | None = None,
) -> tuple[FieldLine, ...]:
    """A container one side has and the other has not, as what is in it.

    A value a patch added or removed has nothing to compare against, so the
    recursion above stops at it and prints the whole thing -- which as a single
    string is a line of JSON, and cut to a limit is a line of JSON severed
    mid-key. What it *is* is the only thing there is to say about it, which is
    decision 165's argument about a new row, one level down.

    An **object** opens into its fields; a **list** opens into its elements,
    and an element that is an object into that element's fields. Those are the
    two shapes a one-sided value has -- one `Sources` element arriving inside a
    list both captures have, and the whole `Sources` list arriving at once --
    and the second is the one that reaches a page as JSON when nothing opens it.

    **A container among those fields is opened too**, to whatever depth it goes.
    Stopping wrote a map layer as `{"id": 0, "name": "Drawing", "order": 2, ...}`
    and an enemy's drops as a line of JSON with a `1e-07` inside it that nothing
    formatted -- 33 lines across three pages, and the only JSON left anywhere.
    A value a reader cannot use is not a shorter way of saying it.

    Each carries its bare field name, not the path: it is *inside* the line
    above it, which already spells the path out, and a renderer that draws
    both would print `Sources [1]` twice on one line.

    Fields it has no value for are left out, for the reason a new row's are:
    a drop nobody linked to a quest carrying a null `questLink` is not news.
    """
    here = within or _Within()
    if isinstance(before, list) != isinstance(after, list):
        whole = before if isinstance(before, list) else after
        if _scalars(whole):
            # Written as the line's own value by :func:`_numbered`. Opening it
            # here as well would print the same list twice, which is the fault
            # a container line printing its children's JSON already was.
            return ()
        return _one_sided_list(whole, isinstance(before, list), limit, here)
    body = before if isinstance(before, dict) else after
    if not isinstance(body, dict) or isinstance(before, dict) == isinstance(after, dict):
        return ()
    return _fields_of(body, isinstance(before, dict), limit, here)


def _fields_of(
    body: dict[str, Any],
    gone: bool,
    limit: int | None,
    within: _Within | None = None,
) -> tuple[FieldLine, ...]:
    """One object's fields, written on whichever side has it.

    The object is an instance of whatever model ``within`` describes, so it is
    that model's ``Meta.hide`` that decides what a changelog leaves out here --
    not the row's. An item's sources are `Source` rows wherever they are held.
    """
    here = within or _Within()
    found: list[FieldLine] = []
    for key in body:
        value = body[key]
        if (
            key == INTERNAL_NAME
            or not _worth_printing(value)
            or here.skip(key)
            or here.repeats_heading(value)
        ):
            continue
        if here.lifts(key) and isinstance(value, dict):
            # The block is the row, so its fields are the row's fields. Only a
            # dict: a lifted field holding one value has nothing to lift and
            # dropping its label would lose the field.
            found.extend(_fields_of(value, gone, limit, here.held(key)))
            continue
        one = _one_value(
            words(key), _first_only(key, value, here), gone, limit, here.held(key)
        )
        if one is not None:
            found.append(one)
    return tuple(found)


def _first_only(key: str, value: Any, within: _Within) -> Any:
    """A list the model says is one value, as that value.

    The game writes a monster's attack as a list of two and only the first is
    the attack. Cut here rather than in the model, because the export carries
    what the game shipped and this is a decision about what a reader is shown.
    """
    style = within.style
    if style is None or key not in style.first_only or not isinstance(value, list):
        return value
    return value[0] if value else value


def _one_value(
    label: str, value: Any, gone: bool, limit: int | None, within: _Within
) -> FieldLine | None:
    """One value, as its own sentence where its model has one and as its parts
    otherwise, or nothing where it has neither.

    A model that says itself in one sentence is written as that sentence and is
    not opened: a drop taken apart is four lines -- item, chance, quantity,
    kind -- and every one of them is a fragment of the same sentence. What the
    sentence is *about* travels with the line, so a renderer that can draw the
    subject does, and one that cannot writes the sentence and loses nothing.

    **A container that opens into nothing is dropped rather than printed.** Its
    own value is a line of JSON -- that is what a container's value *is* -- and
    it opens into nothing exactly when every field inside it was hidden, which
    the row's count already reports. Writing the JSON instead would put back the
    thing the opening exists to remove.
    """
    said = said_of(within.style.model if within.style else None, value, within.names)
    inside = () if said is not None else _opened(value, gone, limit, within)
    if said is None and not inside and _container(value):
        return None
    shown = said.said if said is not None else _short(value, limit)
    return FieldLine(
        label=label,
        before=shown if gone else ABSENT,
        after=ABSENT if gone else shown,
        inside=inside,
        subject=(said, None) if gone else (None, said),
    )


def _container(value: Any) -> bool:
    """Whether a value has things inside it rather than being one thing.

    A list of scalars is not one: :func:`_numbered` writes it on the line
    itself, so the line has a value of its own and is worth keeping.
    """
    return isinstance(value, dict) or (isinstance(value, list) and not _scalars(value))


def _opened(value: Any, gone: bool, limit: int | None, within: _Within) -> tuple[FieldLine, ...]:
    """One field's value as the things inside it, or nothing where it is one value.

    A dict opens into its fields and a list of objects into its elements. A list
    of scalars opens into nothing, because :func:`_numbered` has already written
    it on the line itself, and opening it as well would print it twice.
    """
    if isinstance(value, dict):
        return _fields_of(value, gone, limit, within)
    if isinstance(value, list) and not _scalars(value):
        return _one_sided_list(value, gone, limit, within)
    return ()


def _element_named(value: Any, within: _Within) -> str:
    """What one element of a list is called, or empty where nothing names it.

    **A list of models is a table whose rows have names.** `[0]` is a row
    number, and a reader shown `Talents [0]` has to read to the bottom of the
    entry to find out that it is `Castle Convene`.

    Only where the held model declares which field names it -- `Meta.title`,
    falling back to `Meta.match_on`. A list of things the game names nothing
    keeps its index, which is then the only handle it has, and a placeholder is
    refused the same way a row heading refuses one.
    """
    return within.style.name_of(value) if within.style else ""


def _drawn_as(name: str, within: _Within) -> SubjectKind | None:
    """What sort of thing a named element is, where its model says.

    **Only where the element is named.** An element keeping its index is headed
    `3`, and the wiki has no page filed under that; asking for a picture of it
    would put a red link on every unnamed row of every list.
    """
    if not name or within.style is None:
        return None
    return within.style.drawn


def _one_sided_list(
    elements: list[Any],
    gone: bool,
    limit: int | None,
    within: _Within | None = None,
) -> tuple[FieldLine, ...]:
    """A whole list of **objects** one side has, as one entry per element.

    A list of scalars never reaches here: it is one value, numbered, on the
    line the field already has -- see :func:`_numbered`. What is left is a list
    whose elements have fields of their own, and that is a table.

    **Every element.** A count in place of the tail withholds the values a
    reader came for and does not even buy a shorter page: a remainder of one
    costs the line it saves, and it was the *last* element it withheld.

    A field a changelog leaves out is declared on the model, with the reason
    written beside it and the count said on the page. A blanket cap is neither,
    and this is the difference.
    """
    here = within or _Within()
    named = [(_element_named(one, here), one) for one in elements]
    found = []
    for index, (name, one) in enumerate(named):
        line = _one_value(
            name or str(index + 1), one, gone, limit, here.headed(one)
        )
        if line is not None:
            found.append(
                replace(line, named=bool(name), drawn=_drawn_as(name, here))
            )
    return tuple(found)


def _held(label: str, inside: list[FieldLine]) -> list[FieldLine]:
    """One field that holds things, as the line the things sit under.

    **A container is a heading, not a path.** A row that arrived writes its
    nested fields *under* the field that holds them and a row that changed used
    to write them as `Castle Convene -> Active -> Cooldown`, so the same data
    read two ways depending on which side of the patch it was on. This is the
    changed side taking the arrived side's shape.

    A container has no value of its own to write. Its two sides are whatever is
    inside it, which is what the lines beneath say; every renderer already
    refuses to print a container's own JSON when there are lines under it.
    """
    if not inside:
        return []
    return [FieldLine(label=label, before=ABSENT, after=ABSENT, inside=tuple(inside))]


def _inside(
    before: dict[str, Any],
    after: dict[str, Any],
    depth: int = 0,
    limit: int | None = VALUE_LIMIT,
    within: _Within | None = None,
) -> list[FieldLine]:
    """A nested object, as the fields that moved inside it.

    A field the object's own model hides is skipped and counted here rather
    than further down: the recursion below would otherwise open it and report
    what moved inside a field nobody is being shown.
    """
    here = within or _Within()
    found: list[FieldLine] = []
    for key in sorted(set(before) | set(after)):
        was, now = before.get(key, MISSING), after.get(key, MISSING)
        if was == now and was is not MISSING and now is not MISSING:
            continue
        if here.skip(key):
            continue
        if here.repeats_heading(now) and not _worth_printing(was):
            # The field that named the heading, arriving. A reader has just
            # read it. **Only where nothing was there before**: a value that
            # moved from one name to another is a rename, which is news, and
            # the heading carries only the second half of it.
            continue
        lines = _value_lines(words(key), was, now, depth + 1, limit, here.held(key))
        if here.lifts(key):
            # The block is the row, so what is inside it belongs to this level.
            # A lifted field holding one value has nothing to raise and keeps
            # its own line, which is the only place its label survives.
            for line in lines:
                found.extend(line.inside or (line,))
            continue
        found.extend(lines)
    return found


def _elements(
    before: list[Any],
    after: list[Any],
    depth: int = 0,
    limit: int | None = VALUE_LIMIT,
    within: _Within | None = None,
) -> list[FieldLine]:
    """A list, as the elements that moved.

    Matched with :class:`SequenceMatcher` rather than position for position.
    "The game inserts rows mid-array" is this project's oldest comparison
    lesson and it holds one level down: a value inserted at the front would
    otherwise report every element after it as changed.

    **Every index that moved is written.** A bulk append is long, and long is
    what it was; replacing its tail with a count leaves a reader knowing that
    something arrived and not what.
    """
    was = [json.dumps(one, ensure_ascii=False, sort_keys=True) for one in before]
    now = [json.dumps(one, ensure_ascii=False, sort_keys=True) for one in after]
    moved: list[tuple[int, Any, Any]] = []
    for tag, i1, i2, j1, j2 in SequenceMatcher(None, was, now, autojunk=False).get_opcodes():
        if tag == "equal":
            continue
        for step in range(max(i2 - i1, j2 - j1)):
            here = j1 + step if j1 + step < j2 else i1 + step
            moved.append((
                here,
                before[i1 + step] if i1 + step < i2 else None,
                after[j1 + step] if j1 + step < j2 else None,
            ))
    holds = within or _Within()
    found: list[FieldLine] = []
    for index, old, new in moved:
        # The side that has the element names it: a removal has only the old
        # one. An element nothing names keeps its index, which is then the whole
        # of what is known about where it sat.
        one = new if new is not None else old
        name = _element_named(one, holds)
        lines = _value_lines(
            name or str(index + 1), old, new, depth + 1, limit, holds.headed(one)
        )
        drawn = _drawn_as(name, holds)
        found.extend(
            replace(line, named=bool(name), drawn=drawn) for line in lines
        )
    return found


def _named_card(key: str, names: Names) -> str:
    """A card's own name, for a row the item table only calls `DONTFILL`.

    Asked only where nothing else named the row, and self-limiting: the resolver
    hands back the id unchanged for anything that is not a card, so a row that
    is not one keeps its key and nothing has been guessed at.
    """
    found = names.card_name(key)
    return "" if found == key else found


def _heading_words(body: Any, style: RowStyle) -> frozenset[str]:
    """What the row's heading already says: the name it is titled by and its key.

    Both, because the heading falls back from one to the other and the wiki's
    heading carries only the first. A field repeating either of them says
    nothing a reader has not just read, however deep in the row it sits.

    Gathered as a tuple and filtered afterwards, never put in a set first: an
    **archived** row is whatever shape its capture wrote, and a field a model
    now calls a name was a list of them in some earlier format. Hashing it to
    find out crashes the changelog over a value it was about to discard.
    """
    if not isinstance(body, dict):
        return frozenset()
    said = (
        body.get(style.title_field),
        body.get(style.key_field),
        body.get(style.qualify_field),
    )
    return frozenset(one for one in said if isinstance(one, str) and one)


def _new_fields(
    body: Any,
    style: RowStyle,
    limit: int | None = VALUE_LIMIT,
    gone: bool = False,
    names: Names = UNRESOLVED,
) -> tuple[list[FieldLine], int]:
    """What a row a patch added or removed actually is, and what was left out.

    **Nothing the headings already say is written again.** Three fields name a
    row rather than describe it, and each is written above it: the one it is
    titled by, the one it is keyed by, and the one it is grouped by --
    `Fudd Hat`, `EquipmentHats141` and the `Premium Helmet` the table is headed
    with. Repeating them underneath is the parent-row fault one level up, and
    none of the three is *hidden*: each is shown, immediately above, so none is
    counted either.

    Only the fields it has a value for. A new card's monster, effect, category
    and order are what a reader came for; its empty slots are the noise that
    made showing them at all look unaffordable -- `AssetRepo` alone brings 319
    new rows of eleven fields to one page.

    A field holding a container carries what is inside it, for the reason
    :func:`_one_sided` gives: a whole row is one side and nothing is the other,
    so there is no comparison to drive the recursion and the value would
    otherwise be a line of JSON.

    Args:
        gone: Whether the row left rather than arrived, which decides the side
            its values are written on. Passed in rather than the caller
            flipping the lines afterwards, because a flip that reads only the
            top line loses everything nested under it.
    """
    if not isinstance(body, dict):
        return [], 0
    here = _Within(style, names=names, heading=_heading_words(body, style))
    heading = {
        style.title_field,
        style.key_field,
        style.kind_field,
        style.qualify_field,
    } - {""}
    shown = [
        key
        for key in sorted(body, key=style.rank)
        if key not in style.hidden
        and key not in heading
        and _worth_printing(body[key])
    ]
    left_out = sum(1 for key in body if key in style.hidden)
    lines: list[FieldLine] = []
    for key in shown:
        if here.lifts(key) and isinstance(body[key], dict):
            # The block is the row. Only a dict has anything to lift, and
            # dropping the label of a field holding one value would lose it.
            lines.extend(_fields_of(body[key], gone, limit, here.held(key)))
            continue
        one = _one_value(style.label(key), body[key], gone, limit, here.held(key))
        if one is not None:
            lines.append(one)
    return lines, left_out + here.hidden


def _joined(parent: str, child: str) -> str:
    """Two labels of a collapsed wrapper, as one.

    A label that repeats its parent is written once -- that is the whole of
    `Drops` -> `Drops`. A position keeps the spacing a list already uses, so a
    collapsed element reads `Grants 1` and not `Grants -> 1` -- and it keeps it
    however many collapses have already run into that child, which is what
    `A 1 -> B` is against `A -> 1 -> B`.
    """
    if child == parent:
        return parent
    if child.partition(PATH)[0].isdigit():
        return f"{parent} {child}"
    return f"{parent}{PATH}{child}"


def _collapsed(lines: Sequence[FieldLine]) -> tuple[FieldLine, ...]:
    """A container holding exactly one thing, written as the thing.

    `Enemy.drops` holds a whole drop table whose own field is also `drops`, so
    a page said `Drops`, and then `Drops` again underneath it with nothing in
    between. 3.0 unwrapped that case by hand -- ``# Remove the Drop: Drop: []
    iteration``, on a model with a single field holding a list.

    Stated here over the **lines** rather than over the models, because by this
    point the wrapper's other fields may have gone for reasons the model cannot
    see: `EnemyTable` has three, and two of them name the row it is already
    filed under. A wrapper is a wrapper once there is one thing left in it.

    The container's own value is the JSON of what is inside it, which is what
    every renderer already refuses to print when there are lines beneath; the
    collapse keeps the child's value and joins the two labels.
    """
    found = []
    for line in lines:
        inside = _collapsed(line.inside)
        # **A named element is not collapsed away.** `Detonation` is a talent
        # and `Drops` is a wrapper, and only the wrapper is in the reader's way:
        # a name is what they navigate by, and it is where a renderer that can
        # draw the thing puts the picture.
        if len(inside) == 1 and not line.named:
            only = inside[0]
            found.append(replace(only, label=_joined(line.label, only.label)))
            continue
        found.append(replace(line, inside=inside))
    return tuple(found)


def _row_lines(
    repo: RepoDiff,
    style: RowStyle,
    limit: int | None = VALUE_LIMIT,
    names: Names = UNRESOLVED,
) -> list[RowLine]:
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
        body = repo.rows.get(key)
        if row is None:
            # A row that arrived or vanished whole. It has no before-and-after,
            # so what it *is* is the only thing there is to say -- and saying
            # nothing was 387 empty rows across one patch.
            lines, hidden = _new_fields(
                body, style, limit, gone=kind == "removed", names=names
            )
            shape_only = False
        else:
            shown = [
                change for change in row.fields if change.field not in style.hidden
            ]
            hidden = len(row.fields) - len(shown)
            # Sorted on the field's exported key, which is what the model's
            # declaration order is in. Sorting on the label instead would order
            # the report alphabetically by an English word, which is nobody's
            # layout.
            shown.sort(key=lambda change: style.rank(change.field))
            here = _Within(
                style, names=names, heading=_heading_words(body, style)
            )
            lines = []
            for change in shown:
                made = _value_lines(
                    style.label(change.field),
                    change.before,
                    change.after,
                    limit=limit,
                    within=here.held(change.field),
                )
                if here.lifts(change.field):
                    # The block is the row, so what is inside it belongs at the
                    # row's own level -- the same raising :func:`_inside` does
                    # one level down. Emptying the label instead left the
                    # wrapper standing with nothing in it, and an item whose set
                    # changed was headed by a blank line.
                    for line in made:
                        lines.extend(line.inside or (line,))
                    continue
                lines.extend(made)
            hidden += here.hidden
            shape_only = bool(shown) and all(change.shape_only for change in shown)
        name = style.name_of(body) or _named_card(key, names)
        found.append(
            RowLine(
                kind=kind,
                title=name if name != key else "",
                key=key,
                fields=_collapsed(lines),
                hidden=hidden,
                shape_only=shape_only,
                group=style.kind_of(body),
            )
        )
    return found


def _rows(count: int) -> str:
    return f"{count} row{'' if count == 1 else 's'}"


def _listed(names: list[str]) -> str:
    """`a`, `a and b`, `a, b and c` -- the way a sentence lists things."""
    if len(names) < 2:
        return names[0] if names else ""
    return ", ".join(names[:-1]) + f" and {names[-1]}"


def _reported_elsewhere(
    rows: list[RowLine], style: RowStyle
) -> tuple[PageNote, set[str]] | None:
    """Rows whose every change is a field another comparison answers better.

    `AssetRepo` is the case, and so far the only one: 157 of its 171 changed
    rows on 1.19 -> 1.20 are a picture's byte length, and the assets comparison
    holds every one of them plus 18 more, matched on content rather than on
    length. 2,903 lines of page restating a weaker version of section four.

    Declared by the model (``Meta.reported_by``), never derived: which
    comparison answers a field better is not something the field's name says.
    """
    if not style.reported_by:
        return None
    covered = {
        row.key
        for row in rows
        if row.kind == "changed"
        and row.fields
        and all(one.label in style.reported_labels for one in row.fields)
    }
    if not covered:
        return None
    where = sorted(set(style.reported_by.values()))[0]
    fields = [
        f"`{one}`"
        for one in sorted({
            one.label for row in rows if row.key in covered for one in row.fields
        })
    ]
    return PageNote(
        text=f"**{_rows(len(covered))} changed only in {_listed(fields)}.** "
        f"That is reported by {where}.",
        rows=len(covered),
    ), covered


def _shifted(rows: list[RowLine]) -> tuple[PageNote, set[str]] | None:
    """Rows that moved one numeric field by a constant, said once per constant.

    Fourteen items inserted into the slab order shifted every later item, and
    `SlabItemSortRepo` reported that as **1,514 changed rows** -- this project's
    oldest comparison lesson one level down, where the *value* is the position.
    Said as one line per constant rather than one for the field, because five
    constants is five places rows went in, and that is worth seeing.
    """
    groups: dict[tuple[str, float], set[str]] = {}
    for row in rows:
        if row.kind != "changed" or len(row.fields) != 1:
            continue
        one = row.fields[0]
        try:
            delta = float(one.after) - float(one.before)
        except (TypeError, ValueError):
            continue
        groups.setdefault((one.label, delta), set()).add(row.key)
    big = {key: keys for key, keys in groups.items() if len(keys) >= SHIFT_LIMIT}
    if not big:
        return None
    covered = {key for keys in big.values() for key in keys}
    fields = _listed([f"`{field}`" for field in sorted({one for one, _ in big})])
    ordered = sorted(big.items(), key=lambda one: -len(one[1]))
    # "rose" and "fell" rather than a signed number: a reader is being told what
    # happened to the rows, and `+14` beside "by" reads as an operator.
    way = "rose" if all(delta > 0 for (_, delta), _ in ordered) else "moved"
    # One group covers every row the note counts, so naming the count again
    # would say the same number twice in one sentence.
    moves = _listed([
        f"by {abs(delta):g}" if len(ordered) == 1 else f"by {abs(delta):g} on {len(keys)}"
        for (_, delta), keys in ordered
    ])
    return PageNote(
        text=f"**{_rows(len(covered))} changed only in {fields}.** It {way} "
        f"{moves}.",
        rows=len(covered),
    ), covered


def data_pages(
    diff: ExportDiff,
    limit: int = PAGE_LIMIT,
    value_limit: int | None = VALUE_LIMIT,
    names: Names = UNRESOLVED,
) -> list[Page]:
    """A page per repository that a patch touched.

    Args:
        limit: Rows listed on one page before the rest become a count.
        value_limit: How much of one value is shown, or ``None`` for all of it.
    """
    found = []
    for repo in diff.touched:
        style = style_for(repo.name, repo.category)
        every = _row_lines(repo, style, value_limit, names)
        notes: list[PageNote] = []
        covered: set[str] = set()
        for collapse in (_reported_elsewhere(every, style), _shifted(every)):
            if collapse is not None:
                note, keys = collapse
                notes.append(note)
                covered |= keys
        # The note stands in for the rows, so they leave the table. It carries
        # its own count, which is what keeps the summary line's arithmetic
        # closing over a page that no longer lists them.
        rows = [row for row in every if row.key not in covered]
        # **A row this page reports by nothing is counted by nothing.** A
        # changed row whose every difference was in a field the model hides is
        # not listed and has no note standing in for it, so counting it says a
        # number a reader cannot reconcile with what is in front of them:
        # `ItemRepo` said 1,520 changed over a page listing four, the other
        # 1,516 being the slab position it hides.
        changed = sum(
            1
            for row in every
            if row.kind == "changed" and (row.fields or row.key in covered)
        )
        state = "changed"
        if repo.only_in:
            state = "added" if repo.only_in == diff.new_version else "removed"
        # Asked the way a renderer asks it: a row that arrived or vanished is
        # written whatever it holds, because that it exists at all is the news,
        # and a row that only *changed* is written when it has something left to
        # say. Anything else is a heading that refuses to say what happened.
        writes = [row for row in rows if row.kind != "changed" or row.fields]
        if not writes and not notes and not repo.only_in:
            # **A page with nothing on it is not a page.** Every row this
            # repository changed was changed only in fields it hides, so there
            # is nothing to list and no note standing in for anything:
            # `NpcRepo` between 1.20 and 1.20d is two NPCs whose *derived*
            # placement moved, and that is ours rather than the game's. The
            # page came out as two empty columns under a heading.
            #
            # A repository that arrived or vanished whole is kept even so, on
            # the same reasoning as the row.
            continue
        found.append(
            Page(
                kind="data",
                slug=repo.name,
                title=style.title,
                category=repo.category,
                state=state,
                added=len(repo.added),
                removed=len(repo.removed),
                changed=changed,
                rows=rows[:limit],
                more=max(0, len(rows) - limit),
                shape_only=sum(1 for row in rows if row.shape_only),
                notes=tuple(notes),
            )
        )
    return found


# ----------------------------------------------------------------------
# the logic side


def _rule_line(change: RuleChange) -> RuleLine:
    """One changed rule: the marked rule, and the term lines where there are any.

    **The rule is printed either way**, which is the one thing that changed
    here. Before, a rule the term matcher cut through was shown whole *instead*
    of its bullets and every other rule was shown as bullets alone -- so the
    reader who most needed to see where a change sat, on a rule with a clean
    bullet saying it happened nine times, was the one who never got the rule.
    Two paths for one thing, and the second fired zero times on 1.20b to 1.20c.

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
                # the one a reader cannot see under a rule they can is exactly
                # the number this task removed.
                places=places.get(flatten(edit.after or edit.before), 0),
            )
            for edit in readable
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
    value_limit: int | None = VALUE_LIMIT,
    names: Names = UNRESOLVED,
) -> PatchPages:
    """Every page of one patch.

    Either comparison may be missing -- a capture that never held the artefact
    cannot answer -- and a missing one contributes no pages rather than an empty
    one. A page that exists says something changed.

    Args:
        limit: Entries listed on one page before the rest become a count.
        value_limit: How much of one value is shown, or ``None`` for all of it.
            The app and the terminal want the default; a page a person publishes
            wants ``None``, because a value cut on a page is not the value.
    """
    pages = PatchPages(old_version=old_version, new_version=new_version)
    if data is not None:
        pages.data = data_pages(data, limit, value_limit, names)
        pages.repositories = len(data.repos)
    if logic is not None:
        pages.logic = logic_pages(logic, limit)
        pages.unchanged_rules = logic.unchanged
        tally = logic.readings()
        pages.read, pages.raw, pages.whole = tally.read, tally.raw, tally.whole
    return pages
