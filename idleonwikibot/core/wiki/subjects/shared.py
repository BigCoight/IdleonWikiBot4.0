"""The page type, its notice, and the helpers more than one subject calls.

This module builds no page. A helper one subject calls lives in that
subject's module.
"""

from __future__ import annotations

import math
import re
from dataclasses import dataclass
from fractions import Fraction
from typing import Any

from idleonwikibot.core.bonuses import marks

#: The content model a data page is created under.
JSON_MODEL = "json"


#: The warning every one of these pages carries. On the page, because a page
#: that says it elsewhere says it to nobody.
NOTICE = (
    "This page is written by IdleonWikiBot from the game's own files. "
    "**Do not edit it**: the next run replaces it and your change is lost. "
    "Anything wrong here is wrong in the bot, and is fixed there."
)


@dataclass(frozen=True, slots=True)
class DataPage:
    """One page this project owns, and where it goes."""

    #: The page's full title, namespace included.
    title: str
    text: str
    #: The content model to create it under; empty means the wiki decides.
    content_model: str = ""
    #: A filename safe on any platform, for writing it out beside the export.
    filename: str = ""

    def as_manifest(self) -> dict[str, str]:
        return {
            "title": self.title,
            "file": self.filename,
            "contentModel": self.content_model,
        }


def scaling(one: object) -> dict[str, Any]:
    """One scaling as three fields, or three blanks where there is none."""
    func = getattr(one, "func", "") if one is not None else ""
    return {
        "form": str(func),
        "x1": getattr(one, "x1", None) if one is not None else None,
        "x2": getattr(one, "x2", None) if one is not None else None,
    }


def name_key(name: str) -> str:
    """A talent's name in a form a Cargo query can carry.

    Used for companions as well as talents. **No companion name carries an
    apostrophe today** -- 93 of 93 are clean -- but 18 talent names do, and the
    two lists are written by the same person about the same game; waiting for
    the first one to arrive would mean discovering it as a broken page.

    **Apostrophes are removed, not escaped.** Cargo strips backslashes before
    building SQL, so an apostrophe cannot be escaped into a query -- it ends
    the string and the query fails. Two apostrophes are also italic markup,
    which eats the opening quote as well. Removing them sidesteps both, and
    across the game's 390 distinct talent names it produces **no collisions**.

    Computed here rather than in wikitext so that a page never has to do it: 18
    names carry an apostrophe and the value a query template receives may be
    HTML-escaped, so the same strip written on the wiki has two spellings to
    catch and one chance to be wrong.
    """
    return name.replace("'", "")


def whole(number: object) -> object:
    """A price as a number rather than as a float.

    Every cost, increment and index the shop holds is a whole number, and the
    game stores them as floats. Lua writes a float back out with its point on,
    so a price left alone reaches the page as ``160.0``.
    """
    if number is None:
        return None
    value = float(number)  # type: ignore[arg-type]
    return int(value) if value.is_integer() else value


#: A parenthesised aside -- ``(You have ^ Discoveries)``. Whether it is a readout
#: is decided by :func:`_only_readout` on what is inside it, not by the brackets.
READOUT = re.compile(r"\([^()]*\)")


#: The marks no page can ever carry, from the one place that says so.
_NEVER = frozenset(
    sign for sign, mark in marks.VOCABULARY.items() if not mark.sayable
)


def _only_readout(text: str) -> bool:
    """Whether every mark in this text is one no page can ever carry.

    The test that separates a clause about the upgrade from a clause about the
    reader. *"You've found # of these so far"* has only ``#``, which is always a
    tally of the reader's own; *"the $ that does #x Damage"* has ``$`` beside it,
    and ``$`` is a number a page sometimes has -- so that clause is about the
    upgrade and stays whole.

    False for text with no mark in it at all, which is most text: a sentence
    with nothing to substitute is not a readout of anything.
    """
    found = {character for character in text if character in marks.VOCABULARY}
    return bool(found) and found <= _NEVER


def says(description: str) -> tuple[str, str]:
    """One description split into what it does and what the game reads out.

    A shop description is `@`-separated lines, and some of what the game writes
    is a **readout of your own save** rather than anything about the upgrade:
    `Total Bonus:+$ POW`, `(You have ^ Discoveries)`, `You've found # of these so
    far`. Those say nothing on a page -- there is no save behind it -- and the
    wiki has never printed one.

    They are **split off rather than dropped**, so every word the game wrote is
    still published and a page chooses which part to show. What is left is the
    sentence that describes the upgrade, marks and all.

    Three shapes are split, and one principle picks all three: a clause whose
    only marks are ones no page can ever carry. It is applied to a whole
    `@`-separated part, to a parenthesised aside inside one, and to a trailing
    clause after the last comma.

    **A description is never emptied.** Where every part of it reads as a
    readout the whole thing is kept, because a row whose only sentence is about
    the reader still has to say something. `Min-Maxed Nova Blasts` is that row:
    its one sentence is *"the best tool you've unlocked, which is the $ that
    does #x Damage"*, and it stays whole.
    """
    parts = [one.strip() for one in description.split("@")]
    spare = any(
        part and not part.startswith("Total Bonus") and not _only_readout(part)
        for part in parts
    )
    readouts: list[str] = []
    kept: list[str] = []
    for part in parts:
        if not part:
            continue
        if part.startswith("Total Bonus") or (spare and _only_readout(part)):
            readouts.append(part)
            continue
        for aside in READOUT.findall(part):
            if _only_readout(aside):
                readouts.append(aside.strip())
                part = part.replace(aside, "", 1).strip()
        head, comma, tail = part.rpartition(",")
        if comma and _only_readout(tail):
            readouts.append(tail.strip())
            part = head.strip()
        if part:
            kept.append(part)
    return " @ ".join(kept), " ".join(readouts)


def price(value: Fraction) -> str:
    """A price as a string a page formats exactly.

    Whole above a hundred, two decimals below it. Kept as a string, as the
    spelunking shop's are: the largest is past 1e60, which no float holds to
    the unit.
    """
    if value >= 100:
        return str(math.floor(value + Fraction(1, 2)))
    cents = math.floor(value * 100 + Fraction(1, 2))
    whole, part = divmod(cents, 100)
    return str(whole) if part == 0 else f"{whole}.{part:02d}"


def multiplier(value: float) -> str:
    """A multiplier as the game's ``NotateNumber(..., "MultiplierInfo")`` writes it.

    Two decimals always, rounded half up as the game's ``Math.round`` is, a
    value past a million in ``M``: 2 is ``2.00``, 1.3 is ``1.30``. The game's
    trailing ``#`` is dropped, as its screens drop it.
    """
    if value > 1e6:
        return f"{math.floor(value / 1e6 * 100 + 0.5) / 100:.2f}M"
    return f"{math.floor(value * 100 + 0.5) / 100:.2f}"


def geometric(first: Fraction, ratio: Fraction, count: int) -> Fraction:
    """``first * ratio**level`` summed over levels 0 to ``count - 1``."""
    if count <= 0:
        return Fraction(0)
    if ratio == 1:
        return first * count
    return first * (ratio**count - 1) / (ratio - 1)


def item_field(field: str, value: Any) -> dict[str, Any]:
    """One field of an item's row, or nothing where it holds nothing.

    A nested block is skipped here rather than flattened: those are tables of
    their own. Everything else is written as the kind Cargo declares -- a whole
    number as a number, and anything else as the text it renders to, because an
    enum written straight out reaches the page as ``TypeGen.dQuest``.
    """
    if value is None or value == "" or isinstance(value, (dict, list)):
        return {}
    if isinstance(value, bool):
        # A false flag is left off, where a zero is kept. They are not the same
        # fact: a helmet with 0 weapon power *has* weapon power and it is zero,
        # while a source that is not worked out at runtime simply has nothing to
        # say about it. 110 of 6,284 source rows are true, so writing the other
        # 6,174 out costs 80 KB of a 2 MB page to say nothing.
        return {field: 1} if value else {}
    if isinstance(value, int):
        return {field: value}
    if isinstance(value, float):
        return {field: whole(value)}
    return {field: str(value)}


def figure(value: float) -> str:
    """A number as the per-level notation writes it: up to ten significant figures."""
    return f"{float(value):.10g}"


def per_level(value: float, base: float = 0) -> str:
    """A game mark filled per level: ``{10 per level}``, or ``{50 + 10 per level}``
    over a base. The notation every generated table uses."""
    return curve_text(curve("add", per=value, base=base))


#: The shapes a per-level fill takes, and the fields each needs. ``Module:PerLevel``
#: writes the same shapes from the same fields, and the wiki's Calculator gadget
#: computes a value from them, so a shape is added in all three places or none.
CURVES: dict[str, tuple[str, ...]] = {
    "add": ("per",),
    "addDecay": ("per",),
    "decay": ("x1", "x2"),
    "decayMulti": ("x1", "x2"),
    "double": ("per", "every"),
    "ceil": ("every",),
    "cheaper": ("per",),
    "power": ("per",),
    "intervalAdd": ("x1", "x2"),
    "addRising": ("x1", "x2"),
    "charm": ("x1", "x2"),
}

#: The game's ``addDECAY`` is ``per`` a level up to this level, and slows after it.
ADD_DECAY_KNEE = 50_000


def curve(
    kind: str,
    *,
    per: float | None = None,
    base: float = 0,
    x1: float | None = None,
    x2: float | None = None,
    every: float | None = None,
    offset: float = 0,
    counter: str = "level",
    round: str = "",
) -> dict[str, Any]:
    """A per-level fill as data: the curve a table publishes in place of its text.

    A data page carries this and never the notation, so the module that draws
    it and the gadget that computes a level's value read the same fields.
    ``counter`` names what the value grows with where it is not the level
    (``tier``, ``rarity``); ``offset`` is added to the counter before it is
    used, for every kind; ``round`` is ``down`` where the game floors the
    value. Fields left at their defaults are left out.

    **Which mark a fill stands for is not part of the curve.** The game fills
    ``{``, ``}`` and ``$`` of one row from one curve (an Exotic Market bonus
    shows the bonus, ``1 + bonus/100`` and the bonus rounded up), so the form
    is chosen where the fill is written: :func:`curve_text`'s ``form``.

    Raises:
        ValueError: The kind is not one of :data:`CURVES`, or a field it needs
            is missing. A fill with a missing coefficient would draw a number
            the game does not have.
    """
    given = {"per": per, "x1": x1, "x2": x2, "every": every}
    if kind not in CURVES:
        raise ValueError(f"no per-level curve {kind!r}; the shapes are {sorted(CURVES)}")
    missing = [name for name in CURVES[kind] if given[name] is None]
    if missing:
        raise ValueError(f"a {kind!r} curve needs {', '.join(missing)}")
    out: dict[str, Any] = {"kind": kind}
    out.update({name: whole(float(value)) for name, value in given.items() if value is not None})
    if base:
        out["base"] = whole(float(base))
    if offset:
        out["offset"] = whole(float(offset))
    if counter != "level":
        out["counter"] = counter
    if round:
        out["round"] = round
    return out


def notation_figure(value: float) -> str:
    """A number as a per-level fill writes it.

    Up to ten significant figures, so an exact coefficient (``0.0125``,
    ``1500``) is written in full; a value with more than six is a repeating
    fraction of the game's arithmetic (``16.3333...`` from ``10 * (1 + 19/30)``)
    and is cut to four, never below its whole digits.
    """
    text = f"{float(value):.10g}"
    mantissa = text.split("e")[0].lstrip("-").replace(".", "").lstrip("0")
    if len(mantissa) <= 6:
        return text
    whole_digits = len(str(int(abs(value)))) if abs(value) >= 1 else 0
    return f"{float(value):.{max(4, whole_digits)}g}"


def fitted_curve(found: Any) -> dict[str, Any] | None:
    """A curve from a fit of the game's own expression (``models.common.level_curve``).

    None for a constant, which a page writes as its number rather than as a
    curve, and for no fit.
    """
    if found is None or found.kind == "constant":
        return None
    drawn = _fitted(found)
    if getattr(found, "round", ""):
        drawn["round"] = found.round
    return drawn


def _fitted(found: Any) -> dict[str, Any]:
    if found.kind in ("intervalAdd", "decayMulti", "addRising", "charm"):
        return curve(found.kind, x1=found.x1, x2=found.x2)
    if found.kind == "addDecay":
        return curve("addDecay", per=found.per)
    if found.kind == "ceil":
        return curve("ceil", per=found.per, every=found.every)
    if found.kind == "double":
        return curve("double", per=found.per, every=found.every)
    if found.kind == "decay":
        return curve("decay", x1=found.x1, x2=found.x2, base=found.base)
    if found.kind == "power":
        return curve("power", per=found.per)
    if found.kind == "cheaper":
        return curve("cheaper", per=found.per)
    return curve("add", per=found.per, base=found.base)


def scaling_curve(func: str, x1: float, x2: float) -> dict[str, Any] | None:
    """A curve from one of the game's scalings (a function name and two numbers).

    ``decay`` and ``decayMulti`` are kept; ``bigBase`` is ``x1`` plus ``x2`` a
    level; ``add`` with ``x2`` of 0 and ``addDECAY`` are ``x1`` a level (the
    latter only to level 50,000). None for a scaling with no notation here
    (``add`` with an ``x2``, ``intervalAdd``, ``reduce``): its mark is left for
    the page to say it cannot fill.
    """
    if func in ("decay", "decayMulti"):
        return curve(func, x1=x1, x2=x2)
    if func == "bigBase":
        return curve("add", per=x2, base=x1)
    if func == "addDECAY" or (func == "add" and not x2):
        return curve("addDecay" if func == "addDECAY" else "add", per=x1)
    return None


#: The forms a fill takes from its curve: the value (the game's ``{``), the
#: multiplier ``1 + value / 100`` (its ``}``), and the value rounded up. A
#: curve the game floors writes its value rounded down.
FORMS = ("value", "multi", "up")


def _plural(word: str) -> str:
    """A counter's plural: ``levels``, ``wishes``."""
    return word + ("es" if word.endswith(("s", "sh", "ch", "x")) else "s")


def _counters(one: dict[str, Any]) -> tuple[str, str]:
    """The counter as a factor (``(level − 1)``) and as a term of a sum (``level − 1``).

    The counter is ``level`` or the curve's own ``counter``, plus its ``offset``.
    """
    counter, offset = one.get("counter", "level"), one.get("offset", 0)
    if not offset:
        return counter, counter
    term = f"{counter} {'−' if offset < 0 else '+'} {notation_figure(abs(offset))}"
    return f"({term})", term


def _expression(one: dict[str, Any], scale: float = 1, lead: float = 0) -> str:
    """The curve's value as an expression, its coefficients times ``scale``.

    ``lead`` is added to a constant part where the curve has one (a multiplier's
    1 folded into ``intervalAdd``'s ``x1``).
    """
    n, kind = notation_figure, one["kind"]
    counter, term = _counters(one)
    if kind == "intervalAdd":
        start = lead + one["x1"] * scale
        head = f"{n(start)} + " if start else ""
        if one.get("offset", 0):
            return f"{head}{n(scale)} × ⌊{counter} ÷ {n(one['x2'])}⌋" if scale != 1 else f"{head}⌊{counter} ÷ {n(one['x2'])}⌋"
        return f"{head}{n(scale)} per {n(one['x2'])} {_plural(one.get('counter', 'level'))}"
    if kind in ("add", "addDecay"):
        per, base = one["per"] * scale, one.get("base", 0) * scale
        return f"{n(base)} + {n(per)} per {counter}" if base else f"{n(per)} per {counter}"
    if kind in ("decay", "decayMulti"):
        x1, base = one["x1"] * scale, one.get("base", 0) * scale
        decay = f"{n(abs(x1))} × {counter} ÷ ({n(one['x2'])} + {term})"
        if base:
            return f"{n(base)} {'−' if x1 < 0 else '+'} {decay}"
        return f"−{decay}" if x1 < 0 else decay
    if kind == "power":
        return f"{n(one['per'])}^{counter}"
    if kind == "charm":
        x1, x2 = one["x1"] * scale, one["x2"] * scale
        return (f"min({n(x1)} + {n(x2)} × {counter} ÷ (50 + {term}), {n(x2)}) + "
                f"{n(x2)} × {counter} ÷ (900 + {term})")
    if kind == "double":
        return f"{n(one['per'] * scale)} × {counter} × 2^⌊{counter} ÷ {n(one['every'])}⌋"
    if kind == "cheaper":
        return f"100 × (1 − 1 ÷ (1 + {n(one['per'] * scale)} × {counter} ÷ 100))"
    if kind == "ceil":
        steps = f"⌈{counter} ÷ {n(one['every'])}⌉"
        per = one.get("per", 1) * scale
        return steps if per == 1 else f"{n(per)} × {steps}"
    raise ValueError(f"no per-level curve {kind!r}; the shapes are {sorted(CURVES)}")


def curve_text(one: dict[str, Any], form: str = "value") -> str:
    """The notation of a curve from :func:`curve`, as ``Module:PerLevel`` writes it.

    ``form`` is the mark the fill stands for (:data:`FORMS`):

    - ``value``: ``{20 per level}``, ``{25 + 2.5 per level}``,
      ``{40 × level ÷ (70 + level)}``, ``{N × level × 2^⌊level ÷ 50⌋}``,
      ``{⌈level ÷ 4⌉}``, ``{100 × (1 − 1 ÷ (1 + 1 × level ÷ 100))}`` (a cost
      cut by a bonus that grows without end, ``cheaper``). A ``decayMulti`` curve is a multiplier already:
      ``{1 + 2.4 × level ÷ (70 + level)}``.
    - ``multi``: ``{1 + 0.1633 per level}``, the value in hundredths over 1.
    - ``up``: ``{⌈5 × level ÷ (1000 + level)⌉}``, the value rounded up.

    A curve the game floors (``round`` ``down``) writes its value as
    ``{⌊42.5 + 7.5 per level⌋}``.

    **A multiplier is written without its ``x``.** The game's own text carries
    it after the mark (``}x higher Fuel Capacity``, ``{x Worship Charge``), so
    the fill reads ``{1 + 0.1633 per level}x higher Fuel Capacity``; a fill
    that wrote one too would read ``xx``. A multiplier drawn with no game text
    around it adds its own ``x``.

    Raises:
        ValueError: The kind is not one of :data:`CURVES`, or the form not
            one of :data:`FORMS`.
    """
    if form not in FORMS:
        raise ValueError(f"no fill form {form!r}; the forms are {FORMS}")
    if one["kind"] == "intervalAdd" and form == "multi":
        return "{" + _expression(one, 0.01, lead=1) + "}"
    if one["kind"] == "decayMulti" or form == "multi":
        scale = 1 if one["kind"] == "decayMulti" else 0.01
        return "{1 + " + _expression(one, scale) + "}"
    if form == "up":
        return "{⌈" + _expression(one) + "⌉}"
    if one.get("round") == "down":
        return "{⌊" + _expression(one) + "⌋}"
    return "{" + _expression(one) + "}"


def without_phrases(text: str, phrases: tuple[str, ...]) -> str:
    """The game's text with each phrase cut from where it starts to the end of its
    ``@``-separated line, and a line left empty dropped. For the phrases a
    screen fills from a save (*Total Bonus*): the wiki has none to fill them."""
    lines = []
    for line in text.split("@"):
        cut = min((line.find(one) for one in phrases if one in line), default=-1)
        kept = line[:cut].rstrip() if cut >= 0 else line
        if kept.strip():
            lines.append(kept)
    return "@".join(lines)
