"""Which of the wiki's own number templates a published value is written through.

The wiki has two, and they cover each other exactly. ``{{Numdisplay}}`` is right
at the large end -- it writes ``3 E35`` with the full figure in a tooltip -- and
``{{Chancedisplay}}`` is right at the small, where it writes ``1 in 500 M`` for a
value the other renders as ``2 E-9``. Neither is right everywhere, and choosing
between them is what this module is for.

**Which one a value gets is a property of the field, not of the value.** A
``0.5`` meaning half a level sent to ``Chancedisplay`` publishes as ``1 in 2``,
and a quantity sent there publishes as ``1 in`` its own reciprocal; both are
wrong and both look like answers. So the choice is looked up by field, in
``overrides/wiki/number_templates.toml``, and the value is never inspected to
make it.

**A field name is not enough on its own.** `SailingArtifactRepo`'s `Base find chance`
runs to 1,500,000,000 and `SpelunkingDiscoveryRepo`'s `Chance` to 60,000,000, so a rule
reading the word *chance* would publish ``1 in 6.7 E-10``. An entry names the
repository as well, and a field of the same name on another page is a separate
entry.

**A field nobody has written down is written exactly as it is today.** That is
the refusal that matters: the alternative is a default that guesses, and a guess
here is a wrong number on a public page rather than an error anybody can see.

**``Numdisplay`` is handed the positional form and never the notation.** It takes
``3e35`` and refuses ``2e-09`` -- and refusing means ``<BAD NUMBER>`` plus two
maintenance categories on the page, not a message. :func:`positional` is where
that is guaranteed, and it is why this module reads a value back out of the text
the differ already wrote rather than taking the number from anywhere else.

Wikitext only. The changelog has four renderers -- a terminal, a markdown
document, the app and a wiki page -- and these templates exist on the wiki alone.
"""

from __future__ import annotations

import math
import re
from collections.abc import Sequence
from dataclasses import dataclass
from decimal import Decimal
from enum import StrEnum
from fractions import Fraction
from functools import cache
from typing import Protocol, overload

from idleonwikibot.core.extract.evaluate_values import js_round
from idleonwikibot.core.wiki import template
from idleonwikibot.models._core.types import whole_or_float
from idleonwikibot.repos._core.overrides import load

#: Where a field's path is joined in a changelog label, the same separator
#: `diff.changelog` writes. Only the last segment is looked up: `Sources > 3 >
#: Chance` and `Sources > 19 > Chance` are one field inside two elements of one
#: list, not two questions.
PATH = " → "

#: What :func:`wiki.values.scientific` writes, which is this project's own
#: notation and not any language's. Matched to read the number back out.
NOTATION = re.compile(r"^(-?\d+(?:\.\d+)?)x10\^(-?\d+)$")

#: A number written out in full, which is what :func:`wiki.values.number` gives.
WRITTEN = re.compile(r"^-?\d+(?:\.\d+)?$")

#: The last of `Module:NumberFormater`'s six suffixes, counted in bands of three
#: powers of ten from ``K``. ``QQ`` ends at 1e21; past that the game stops using
#: suffixes and writes an exponent, and every figure from there up sits in one
#: band, which is what :func:`readable` needs to know to group them the same way.
LAST_SUFFIX = 6


class Template(StrEnum):
    """The three answers a field can have.

    `Plain` is an answer and not an absence: it is written down for a field that
    looks like it wants a template and must not have one, so that the next
    person to read the file finds the reason rather than the gap.
    """

    Numdisplay = "numdisplay"
    Chancedisplay = "chancedisplay"
    Plain = "plain"


#: The template each answer calls, by name on the wiki. `Plain` calls none.
CALLS = {
    Template.Numdisplay: "Numdisplay",
    Template.Chancedisplay: "Chancedisplay",
}


@dataclass(frozen=True, slots=True)
class Choice:
    """One field's answer, and the evidence written down for it."""

    template: Template
    source: str


class Unwritable(ValueError):
    """A value the named template would refuse, so nothing is written."""


@cache
def choices() -> dict[tuple[str, str], Choice]:
    """Every field's answer, keyed by repository and field name.

    Raises:
        ValueError: If an entry names a template that does not exist, quotes no
            evidence, or repeats a field the file has already answered. A second
            answer for one field is a disagreement rather than a precedence
            rule, and inventing a winner would hide the day one is written.
    """
    found: dict[tuple[str, str], Choice] = {}
    for entry in load("number_templates").get("field", []):
        where = (str(entry["repository"]), str(entry["name"]))
        named = str(entry.get("template", ""))
        if named not in tuple(Template):
            raise ValueError(
                f"number_templates.toml {where[0]}.{where[1]}: {named!r} is not "
                f"one of {', '.join(Template)}"
            )
        if not str(entry.get("from", "")):
            raise ValueError(
                f"number_templates.toml {where[0]}.{where[1]}: no evidence quoted"
            )
        if where in found:
            raise ValueError(
                f"number_templates.toml answers {where[0]}.{where[1]} twice"
            )
        found[where] = Choice(Template(named), str(entry["from"]))
    return found


def chosen(repository: str, label: str) -> Template:
    """Which template one field's values go through.

    Args:
        repository: The class name whose page this is -- ``MonsterRepo``.
        label: The field's label as the changelog prints it. A path is allowed
            and only its last segment is looked up.

    Returns:
        The answer written down, or :attr:`Template.Plain` where the field has
        no entry -- which means the value is written exactly as it is today.
    """
    leaf = label.rpartition(PATH)[2] or label
    found = choices().get((repository, leaf))
    return found.template if found else Template.Plain


def positional(text: str) -> str:
    """One published number as digits the templates can read.

    The changelog writes a number through :mod:`wiki.values`, which falls back
    to ``2x10^33`` at both ends of the scale. That is this project's own
    notation and no template parses it, so it is read back and written out in
    full here.

    **In full, never as an exponent.** ``Numdisplay`` takes ``3e35`` and refuses
    ``2e-09``, and refusing puts ``<BAD NUMBER>`` and two maintenance categories
    on the page rather than a message. Writing every value positionally means no
    field can reach that refusal, whatever its magnitude turns out to be next
    patch.

    Raises:
        Unwritable: If the text is not a number this module wrote.
    """
    if WRITTEN.match(text):
        return text
    found = NOTATION.match(text)
    if found is None:
        raise Unwritable(f"{text!r} is not a number")
    mantissa, exponent = found.groups()
    written = f"{Decimal(mantissa).scaleb(int(exponent)):f}"
    return written.rstrip("0").rstrip(".") if "." in written else written


def figure(value: object, digits: int = 10) -> str:
    """A number to ``digits`` significant figures, written positionally.

    **Never an exponent.** Python's ``g`` writes ``2e-09`` and ``1e+16``, which
    ``Numdisplay`` refuses; the digits are written out instead (``0.000000002``).

    Raises:
        Unwritable: If the value is infinite or not a number.
    """
    number = float(value)  # type: ignore[arg-type]
    if not math.isfinite(number):
        raise Unwritable(f"{value!r} is not a finite number")
    text = f"{number:.{digits}g}"
    return f"{Decimal(text):f}" if "e" in text else text



@overload
def to_places(value: float, places: int) -> float: ...
@overload
def to_places(value: None, places: int) -> None: ...
@overload
def to_places(value: float | None, places: int) -> float | None: ...
def to_places(value: float | None, places: int) -> float | None:
    """A figure as a page shows it to ``places`` decimal places: ``3.333`` to one place is ``3.3`` (Python's
    rounding of the float, a half to the even neighbour where the float holds it exactly); None stays None."""
    return None if value is None else round(value, places)


def nonzero(value: int) -> int | None:
    """A count, or None where it is 0: a cell left empty where nothing is needed."""
    return value if value else None


def places_then_commas(value: float, places: int, whole_from: float) -> str:
    """A figure to ``places`` decimal places below ``whole_from``, and whole with commas from there:
    ``2.01``, ``2,000,000``."""
    return f"{value:.{places}f}" if value < whole_from else f"{value:,.0f}"


class Labelled(Protocol):
    """An amount with the label a page writes after it (``5`` ``STR``)."""

    @property
    def label(self) -> str: ...

    @property
    def amount(self) -> float: ...


def signed_amounts(amounts: Sequence[Labelled]) -> str:
    """Amounts with their labels, each signed: ``+5 STR, -1 AGI``."""
    return ", ".join(f"{'+' if one.amount > 0 else ''}{whole_or_float(one.amount)} {one.label}" for one in amounts)

def wrapped(repository: str, label: str, text: str) -> str:
    """One side of a changelog line, through the template its field takes.

    Args:
        repository: The class name whose page this is.
        label: The field's label, as the changelog prints it.
        text: The side as every renderer has it -- a whole sentence, a name, or
            a number.

    Returns:
        The template call, or ``text`` unchanged. **Unchanged is the answer for
        everything that is not a bare number**: a drop's ``1100000x Glowfish
        Tail (0.001)`` is a sentence, and wrapping a sentence in a number
        template would hand the wiki a string where it wants a figure.

        **So a chance written inside a sentence keeps this project's own
        notation.** ``{{ItemDisplay|CardsZ27}} (1x10^-7)`` is one line of one
        page today and stays as it is: replacing the run of characters that is
        the chance would need the renderer to know which run that is, and the
        one substitution a side allows is already spent drawing the item.
    """
    call = CALLS.get(chosen(repository, label))
    if call is None:
        return text
    try:
        return template.inline(call, positional(text))
    except Unwritable:
        return text


def readable(value: float) -> str:
    """Whether two values come out of the template as one string.

    Not used to render anything -- :func:`wrapped` hands the wiki the figure and
    the wiki writes it. This is `Module:NumberFormater`'s own arithmetic in
    Python so that a check can ask whether the two sides of a changed line
    publish alike, which is the failure the field list exists to keep off the
    page. **The text it returns is not the wiki's text**; only whether two of
    them are equal carries any meaning.

    The module keeps **three significant figures and rounds up**, so 261,725 and
    261,410 are both ``262 K``, and 9,999 and 10,000 are both ``10 K``.

    **A suffix covers three powers of ten and the figure stays inside it**,
    which is where the tempting wrong answer is: rounding up can carry into a
    fourth digit and the carry does *not* move to the next suffix. 999,001 and
    999,999 are both ``1000 K`` and 1,000,000 is ``1 M``, so the first two are
    one answer and the third is another -- taking the carry into ``M`` would
    make all three agree and hide a change between the last two.
    """
    size = abs(Decimal(repr(float(value))))
    sign = "-" if value < 0 else ""
    if size < 1000:
        return f"{sign}{size:f}"
    digits = f"{size:f}".partition(".")[0]
    band = (len(digits) - 1) // 3
    if band > LAST_SUFFIX:
        # Past the last suffix the game stops banding and writes an exponent,
        # so the whole range from 1e21 up is one band and the mantissa carries
        # the three figures.
        shown = _ceiled(digits, len(digits) - 3).scaleb(-2)
        return f"{sign}{shown.normalize()}E{len(digits) - 1}"
    places = 2 - (len(digits) - 1 - 3 * band)
    shown = _ceiled(digits, 3 * band - places).scaleb(-places)
    return f"{sign}{shown.normalize()}b{band}"


def _ceiled(digits: str, dropped: int) -> Decimal:
    """``digits`` with the last ``dropped`` taken off and rounded up.

    Done on the string rather than by dividing. The largest figures a page shows
    are past 1e38 and a float stops being exact around 1e15, so the arithmetic
    would move a digit the game never moved.
    """
    if dropped <= 0:
        return Decimal(digits)
    kept, rest = digits[:-dropped] or "0", digits[-dropped:]
    return Decimal(kept) + (1 if rest.strip("0") else 0)


def exact(value: float) -> str:
    """An exact figure in full, with separators: a price the reader pays."""
    return f"{int(value):,}" if float(value).is_integer() else f"{value:,}"


def price(value: Fraction) -> str:
    """A price as a string a page formats exactly.

    Whole above a hundred, two decimals below it. Kept as a string, as the spelunking shop's are: the largest is
    past 1e60, which no float holds to the unit.
    """
    if value >= 100:  # noqa: PLR2004 -- a hundred: whole from here
        return str(math.floor(value + Fraction(1, 2)))
    cents = math.floor(value * 100 + Fraction(1, 2))
    units, part = divmod(cents, 100)
    return str(units) if part == 0 else f"{units}.{part:02d}"



def multiplier(value: float) -> str:
    """A multiplier as the game's ``NotateNumber(..., "MultiplierInfo")`` writes it.

    Two decimals always, rounded half up as the game's ``Math.round`` is, a value past a million in ``M``: 2 is
    ``2.00``, 1.3 is ``1.30``. The game's trailing ``#`` is dropped, as its screens drop it.
    """
    if value > 1e6:  # noqa: PLR2004 -- a million: written in M from here, as the game writes it
        return f"{js_round(value / 1e6 * 100) / 100:.2f}M"
    return f"{js_round(value * 100) / 100:.2f}"


#: A figure in scientific notation, split into its lead digit, the rest and the exponent.
_SCIENTIFIC = re.compile(r"^(?P<lead>\d)\.(?P<rest>\d+)e(?P<exponent>[-+]\d+)$")


def chance_text(value: float | None) -> str:
    """A chance as a table draws it: ``{{Chancedisplay}}`` of its figure, a dash for none."""
    if value is None or value <= 0:
        return "&mdash;"
    found = _SCIENTIFIC.match(f"{value:.14e}")
    if found is None:
        raise ValueError(f"{value!r} is no figure")
    lead, rest, exponent = found["lead"], found["rest"], int(found["exponent"])
    if exponent >= 0:
        text = re.sub(r"\.$", "", f"{value:.15f}".rstrip("0"))
    else:
        text = ("0." + "0" * (-exponent - 1) + lead + rest).rstrip("0")
    return "{{Chancedisplay|" + text + "}}"


def colour_code(red: int, green: int, blue: int) -> str:
    """A colour as the page writes one: ``#959494`` for 149, 148, 148."""
    return "#" + "".join(format(one, "02x") for one in (red, green, blue))


def and_beyond(value: object, beyond: bool) -> str:
    """A number (:func:`figure`), written ``26+`` where what it holds holds past it too."""
    return figure(value) + ("+" if beyond else "")
