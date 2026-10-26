"""Where a field sits inside a row, and the words its heading takes."""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field
from typing import Any

from idleonwikibot.core.diff.changelog.common import NOTHING
from idleonwikibot.core.diff.presentation.row_style import RowStyle
from idleonwikibot.core.diff.subjects import UNRESOLVED, Names, SubjectKind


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
    A new nametag carries eight such lines -- ``strength: 0``, ``agility: 0``,
    ``wisdom: 0`` -- in front of its two real bonuses.

    **Only on a one-sided row.** A field that really moved to zero is a
    comparison -- ``50 -> 0`` is the whole news of a nerf -- and it goes down
    another path, where both sides are written whatever they are.

    :data:`NOTHING` says nothing for the same reason a zero does: it is the
    game's own empty, and `Special type` holds it on every enemy that has
    none.
    """
    if isinstance(value, str) and value.strip() == NOTHING:
        return False
    return bool(value)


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
