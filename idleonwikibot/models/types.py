"""Field types for game data.

3.0 carried custom ``Integer`` and ``Boolean`` classes whose main job was stopping
large values printing in scientific notation, and which silently returned ``-1``
for anything they could not parse. Both are gone: pydantic v2 plus our own encoder
handle the formatting, and bad values are now reported rather than swallowed.

What remains is the one transformation that genuinely belongs to this game's data:
its text is underscore-separated.
"""

from __future__ import annotations

import string
from typing import Annotated, Any

from pydantic import BeforeValidator, PlainSerializer


def despace(text: str) -> str:
    """Turn ``Quick_Ref_Access`` into ``Quick Ref Access``.

    3.0 did this with ``formatStr(..., replaceUnderscores=True)`` at parse time, on
    nearly every value, including ones where it was wrong. Making it a type means
    it applies exactly where it is declared.

    A leading pipe is preserved: some description fields use ``|`` as a line break
    and 3.0's helper deliberately kept it when it started the string.

    Public because the item types assemble descriptions in Python -- joining
    eight game-wrapped lines into one paragraph -- rather than validating a
    single field.
    """
    result = text.replace("_", " ")
    if result[:1] != "|":
        result = result.replace("|", " ")
    return result.strip()


def _despace(value: Any) -> Any:
    """Validator form of :func:`despace`, tolerant of non-strings.

    Anything that is not a string is passed through so that pydantic raises a
    proper error naming the field rather than this guessing.
    """
    if not isinstance(value, str):
        return value
    return despace(value)


def _numeric(value: Any) -> Any:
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


def _flag(value: Any) -> Any:
    """The game writes booleans as ``"0"``/``"1"``.

    3.0 treated *anything* other than ``"1"`` as false, so a malformed value became
    a silent ``False``. Here anything unrecognised falls through to pydantic and
    fails.
    """
    if isinstance(value, str) and value in {"0", "1"}:
        return value == "1"
    if isinstance(value, int) and value in {0, 1}:
        return bool(value)
    return value


#: Words the game writes into a numeric cell to mean "nothing here". Distinct from
#: the placeholder *row* names in overrides/placeholders.toml: this is about a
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
        "null",
        "n/a",
        "na",
        # The gem shop writes this where a price belongs on the rows it has
        # not filled in -- the ones whose name reads `NAME OF ITEM`.
        "gemcostnum",
    }
)


def _maybe_numeric(value: Any) -> Any:
    """Like :func:`_numeric`, but known blanks become ``None``.

    Some columns are numeric for real rows and a word like ``filler`` for the
    game's unfinished template rows. Refusing the row outright would drop it from
    the ordered export and shift every later index; coercing it to 0 would invent
    data. ``None`` says what is true: no value.
    """
    if isinstance(value, str) and value.strip().lower() in BLANK_WORDS:
        return None
    return _numeric(value)


def _plain_number(value: float) -> float | int:
    """Serialise 1000.0 as 1000 so versions do not diff over formatting."""
    if isinstance(value, float) and value.is_integer():
        return int(value)
    return value


def titlecase(text: str) -> str:
    """Title-case a short category name: ``ORE`` becomes ``Ore``.

    Deliberately a separate type from :data:`DisplayText` rather than part of it.
    Title-casing belongs on short category labels only -- applied to a description
    it would produce "Adds The Sneaking Skill To Your QuickRef Menu". 3.0 called
    ``string.capwords`` in exactly one place, on an item's ``Type``.

    ``capwords`` capitalises the first *character* of each word, which is right
    here: changing it to the first letter would turn ``4th Anniversary`` into
    ``4Th Anniversary`` in 324 exported strings. Callers whose text starts with
    punctuation strip it first -- see `models/item/statue.py`.
    """
    return string.capwords(despace(text))


def _titlecase(value: Any) -> Any:
    """Validator form of :func:`titlecase`, tolerant of non-strings."""
    if not isinstance(value, str):
        return value
    return titlecase(value)


#: Underscore-separated game text, rendered readable.
DisplayText = Annotated[str, BeforeValidator(_despace)]

#: A short category label, title-cased. For labels, never for prose.
TitleText = Annotated[str, BeforeValidator(_titlecase)]

#: The name the game itself shows for a row whose key is an internal id, filled
#: in by the repository from ``scripts.MonsterDefinitions`` or
#: ``scripts.ItemDefinitions*`` (decision 109). Spaced, like every other name the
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

#: A number the game may have written as a string.
Numeric = Annotated[
    float, BeforeValidator(_numeric), PlainSerializer(_plain_number, return_type=float)
]

#: An integer the game may have written as a string.
Count = Annotated[int, BeforeValidator(_numeric)]

#: A boolean the game wrote as "0" or "1".
Flag = Annotated[bool, BeforeValidator(_flag)]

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
    "MaybeNumeric",
    "Numeric",
    "TitleText",
    "despace",
    "titlecase",
]
