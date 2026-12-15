"""Field types for game data.

**No custom numeric or boolean type.** pydantic plus this project's own encoder
handle the formatting, and a bad value is reported rather than swallowed -- a type
that returns ``-1`` for anything it cannot parse turns every parse failure into a
plausible number.

What remains is the one transformation that genuinely belongs to this game's data:
its text is underscore-separated.
"""

from __future__ import annotations

import string
from typing import Annotated

from pydantic import (
    AfterValidator,
    BeforeValidator,
    Field,
    GetCoreSchemaHandler,
    PlainSerializer,
)
from pydantic_core import core_schema

from idleonwikibot.models._core.units import Percent


def despace(text: str) -> str:
    """Turn ``Quick_Ref_Access`` into ``Quick Ref Access``.

    **A type rather than a parse-time flag**, so it applies exactly where it is
    declared and not to nearly every value including the ones where it is wrong.

    A leading pipe is preserved: some description fields use ``|`` as a line
    break.

    Public because the item types assemble descriptions in Python -- joining
    eight game-wrapped lines into one paragraph -- rather than validating a
    single field.
    """
    result = text.replace("_", " ")
    if result[:1] != "|":
        result = result.replace("|", " ")
    return result.strip()




def _numeric(value: object) -> object:
    """Accept the numbers the game writes as strings, e.g. ``"0.008"`` or ``"1e3"``.

    Values that are not numeric are passed through untouched so that pydantic
    raises a proper validation error naming the field, rather than this validator
    guessing.
    """
    if isinstance(value, str):
        try:
            number = float(value)
        except ValueError:
            return value
        return int(number) if number.is_integer() else number
    return value


def _percent_as_fraction(value: object) -> object:
    """A percent the game ships (``5``) as the fraction it is (``0.05``); anything not a number as it came."""
    number = _numeric(value)
    if isinstance(number, int | float) and not isinstance(number, bool):
        return Percent.to_fraction(number)
    return number


def _flag(value: object) -> object:
    """The game writes booleans as ``"0"``/``"1"``.

    Anything unrecognised falls through to pydantic and fails. Treating
    *anything* other than ``"1"`` as false makes a malformed value a silent
    ``False``.
    """
    if isinstance(value, str) and value in {"0", "1"}:
        return value == "1"
    if isinstance(value, int) and value in {0, 1}:
        return bool(value)
    return value


#: Words the game writes into a numeric cell to mean "nothing here". Distinct from
#: the placeholder *row* names in overrides/layout/placeholders.toml: this is about a
#: single empty cell, that is about a whole row being padding.
#:
#: ``f`` is the game's own, not an artefact of reading it: the bundle ships
#: ``"4th_Bucket! 1 2 3000 f Adds_yet_another_bucket_at_the_Well!"`` as one
#: string. Measured on 1.20a, a bare ``f`` appears 196 times across 8 sections --
#: 105 in ``SpelunkRocks``, 81 in ``HolesBuildings``, and singly elsewhere -- and
#: always where a number would otherwise be. Adding it can only affect
#: :data:`MaybeNumeric` fields, where it is a hard validation failure today, so
#: no value that currently exports changes.
BLANK_WORDS = frozenset(
    {
        "",
        "-",
        "_",
        "f",
        "filler",
        "blank",
        "none",
        "no",
        "null",
        "n/a",
        "na",
        # The gem shop writes this where a price belongs on the rows it has
        # not filled in -- the ones whose name reads `NAME OF ITEM`.
        "gemcostnum",
    }
)


def _maybe_numeric(value: object) -> object:
    """Like :func:`_numeric`, but known blanks become ``None``.

    Some columns are numeric for real rows and a word like ``filler`` for the
    game's unfinished template rows. Refusing the row outright would drop it from
    the ordered export and shift every later index; coercing it to 0 would invent
    data. ``None`` says what is true: no value.
    """
    if isinstance(value, str) and value.strip().lower() in BLANK_WORDS:
        return None
    return _numeric(value)


def _maybe_text(value: object) -> object:
    """A text field's blank word (``no``, ``filler``) as nothing; any other text as it ships."""
    if isinstance(value, str) and value.strip().lower() in BLANK_WORDS:
        return None
    return value


#: The largest magnitude a float carries every integer up to. Past it the
#: nearest float to a round number is not that number, so writing it out as an
#: integer prints the gap as digits.
EXACT_TO = 2.0**53


def writes_as_integer(value: object) -> bool:
    """Whether this number should be *written out* as an integer.

    About writing, not about validating: a `Count` above :data:`EXACT_TO` is
    still an integer and Python holds it exactly. Applying this rule when
    reading a row instead refuses four bribes whose cost is 7.1e19, because
    pydantic will not build an `int` field from a float that large.

    **Only where the integer is the number.** A cooking requirement of
    ``2.5e43`` is a float whose nearest neighbour is 27 digits away, so
    ``int()`` of it writes ``25000000000000002205340351326605660175466496`` --
    a value that looks exact, is not, and cannot be typed back in. Above
    :data:`EXACT_TO` the float stays a float and prints as ``2.5e+43``, which is
    what the game ships.

    The one rule, in one place: the JSON writer asks the same question, and two
    copies of it drift apart the first time one is fixed.
    """
    return isinstance(value, float) and value.is_integer() and abs(value) < EXACT_TO


def _plain_number(value: float) -> float | int:
    """Serialise 1000.0 as 1000 so versions do not diff over formatting."""
    return int(value) if writes_as_integer(value) else value


def whole_or_float(value: object) -> int | float:
    """A number as an int where it is whole, else as the float it is."""
    number = float(value)  # type: ignore[arg-type]
    return int(number) if number.is_integer() else number


def titlecase(text: str) -> str:
    """Title-case a short category name: ``ORE`` becomes ``Ore``.

    Deliberately a separate type from :data:`DisplayText` rather than part of it.
    Title-casing belongs on short category labels only -- applied to a description
    it would produce "Adds The Sneaking Skill To Your QuickRef Menu". The one
    place it belongs is an item's ``Type``.

    ``capwords`` capitalises the first *character* of each word, which is right
    here: changing it to the first letter would turn ``4th Anniversary`` into
    ``4Th Anniversary`` in 324 exported strings. Callers whose text starts with
    punctuation strip it first -- see `models/world_1/statues/statue.py`.
    """
    return string.capwords(despace(text))


def _titlecase(value: object) -> object:
    """Validator form of :func:`titlecase`, tolerant of non-strings."""
    if not isinstance(value, str):
        return value
    return titlecase(value)


class GameText(str):
    """The game's text, in both the form it ships and the form it reads in.

    **A string, first.** Everything that worked on a plain string works on this
    -- comparison, slicing, formatting, `in` -- because the value *is* the
    readable form. What it adds is :attr:`raw`, the text as it arrived, which
    the readable form throws away: `+{_Base_HP` becomes `+{ Base HP` and there
    is then no way back to the underscores a consumer might want to split on.

    Both forms cross into TypeScript. The exported data carries the raw text and
    a `GameText` class that derives the readable form by these same rules, so a
    consumer reading a field without asking for a form gets the same, and can
    still reach `.raw`. **The class is what crosses, not two strings**: two
    strings would let the pair drift the first time either side reformatted one.

    :attr:`raw` is the text as it reached the field, which for a column read
    straight from a section is the game's own bytes and for a description this
    project assembles from eight wrapped lines is the assembly. It is not a
    promise about the bundle; it is a promise about what was thrown away here.
    """

    __slots__ = ("raw",)

    #: The text as it arrived, underscores and all.
    raw: str

    def __new__(cls, value: str) -> GameText:
        text = super().__new__(cls, despace(value))
        object.__setattr__(text, "raw", str(value))
        return text


def shipped(text: object) -> str:
    """The game's text as it ships, underscores and marks kept: a :class:`GameText`'s ``raw``."""
    return text.raw if isinstance(text, GameText) else str(text)


def spaced(text: object, joined: bool = False) -> str:
    """The game's text with its underscores made spaces, and nothing else.

    Pipes and edge spaces are kept, and a :class:`GameText` is read from its
    shipped form, so ``str(text)`` (which :func:`despace` also strips and
    de-pipes) is the wrong call where the text is placed on a page as it is.
    ``joined`` reads the game's lines as one: each pipe a space, each run of
    spaces one, none at either end.
    """
    raw = shipped(text).replace("_", " ")
    return " ".join(raw.replace("|", " ").split()) if joined else raw


def spaced_words(text: object) -> list[str]:
    """The game's ``|``-separated words (one per level of a task or a purchase), each :func:`spaced`."""
    return spaced(text).split("|")


class TwoForms:
    """Marks a field as carrying both forms of the game's text.

    The annotation stays ``str`` so that every repository can go on handing a
    field the column it read, and so that nothing type-checks against a form of
    the value it has no business knowing about. What the marker buys is the one
    reader that does need to know: the TypeScript emitter, which declares the
    field as `GameText` rather than `string`. Without it the emitter sees a
    plain ``str`` and quietly publishes half the value.
    """


#: Underscore-separated game text, rendered readable, with the original kept.
#:
#: Annotated as ``str`` and validated into a :class:`GameText`, so a caller
#: assigns and compares it as the string it is while the raw form stays
#: reachable to whatever needs it.
def _as_shipped(value: object) -> object:
    """A :class:`GameText` as the text it shipped as, so a field it is handed again keeps its raw form."""
    return value.raw if isinstance(value, GameText) else value


DisplayText = Annotated[str, BeforeValidator(_as_shipped), AfterValidator(GameText), TwoForms()]

#: A short category label, title-cased. For labels, never for prose.
TitleText = Annotated[str, BeforeValidator(_titlecase)]

#: The name the game itself shows for a row whose key is an internal id, filled
#: in by the repository from ``scripts.MonsterDefinitions`` or
#: ``scripts.ItemDefinitions*``. Spaced, like every other name the
#: wiki publishes -- the two repositories that already resolved theirs store it
#: that way, and a second convention would make the same name compare unequal
#: depending on which repository it came from.
#:
#: ``None``, never the id, where the game ships no name for it: those rows are
#: the interesting ones, and repeating the id back would hide a visible gap
#: behind something that reads like an answer. Which namespace a repository asks
#: is stated on the repository -- see :mod:`repos.names` for why guessing is not
#: an option.
ShippedName = DisplayText | None

#: Game text where the game may write a blank word instead (a Gambit bonus's ``no`` note): nothing there.
MaybeText = Annotated[DisplayText | None, BeforeValidator(_maybe_text)]

#: A number the game may have written as a string.
Numeric = Annotated[
    float, BeforeValidator(_numeric), PlainSerializer(_plain_number, return_type=float)
]

#: An integer the game may have written as a string.
Count = Annotated[int, BeforeValidator(_numeric)]

#: A boolean the game wrote as "0" or "1".
Flag = Annotated[bool, BeforeValidator(_flag)]

#: A chance the game writes in percentage points, published as a fraction.
#:
#: The game ships `5` for a rate of five percent. Publishing the 5 hands a
#: consumer a number that multiplies correctly into nothing: every arithmetic
#: use of it is a hundred times out, and neither the type nor the field name
#: says which of the two it is. The fraction is the form that composes.
Fraction = Annotated[
    float,
    BeforeValidator(_percent_as_fraction),
    PlainSerializer(_plain_number, return_type=float),
]

#: A numeric column that is a word like "filler" on the game's template rows.
MaybeNumeric = Annotated[
    float | None,
    BeforeValidator(_maybe_numeric),
    PlainSerializer(_plain_number, return_type=float, when_used="unless-none"),
]

__all__ = [
    "BLANK_WORDS",
    "Count",
    "DisplayText",
    "Flag",
    "Fraction",
    "GameText",
    "TwoForms",
    "MaybeNumeric",
    "MaybeText",
    "Numeric",
    "TitleText",
    "despace",
    "spaced",
    "spaced_words",
    "writes_as_integer",
    "titlecase",
]


class GameId(str):
    """An id as the game writes it, validated as text and kept as its own type, so the page's writer
    knows what it names."""

    @classmethod
    def __get_pydantic_core_schema__(cls, source: type[object], handler: GetCoreSchemaHandler) -> core_schema.CoreSchema:
        return core_schema.no_info_after_validator_function(cls, core_schema.str_schema())


class ItemId(GameId):
    """An item's id as the game writes it (``ArcBallOmega``). A page publishes the item's name in
    its place, read through the item data, so no layer below the page spells an item's name."""



class MonsterId(GameId):
    """A monster's id as the game writes it (``babaMummy``): a companion, a boss. A page publishes the
    monster's name in its place, so no layer below the page spells a monster's name."""


class QuestKey(str):
    """A quest's key, ``<NPC>: <quest>``, the NPC by its spaced game name. A page publishes it with the NPC
    named by the title of its page."""

#: A probability already written as a fraction, 0 to 1: a draw's chance, an item's share of one.
Chance = Annotated[float, Field(ge=0, le=1)]

#: An amount of something: a price, a total cost, the size of a bonus.
Amount = Numeric
