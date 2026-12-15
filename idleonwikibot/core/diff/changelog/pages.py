"""What a changelog holds: pages of row, field and rule lines, and the notes beside them."""

from __future__ import annotations

from dataclasses import dataclass, field, replace

from idleonwikibot.core.diff.changelog.common import PATH
from idleonwikibot.core.diff.subjects import Subject, SubjectKind
from idleonwikibot.core.diff.term_edit import said
from idleonwikibot.core.diff.whole import MarkedRow


@dataclass(frozen=True, slots=True)
class FieldLine:
    """One field of one row, before and after.

    ``note`` marks a line that is a remark about the field rather than a value
    of it -- how many more elements of a list changed than are listed. Every
    renderer reads it as a sentence rather than pushing it through the
    before-and-after columns, which have nothing to put in them: a remark
    driven through those columns comes out as `7 more elements changed:  -> `.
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
    #: all: a number a reader cannot check against the marks below it is worse
    #: than no number.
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
