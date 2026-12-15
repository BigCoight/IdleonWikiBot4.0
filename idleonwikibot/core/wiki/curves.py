"""Per-level fills as data, and the notation they are written in.

A table publishes a fill as its curve (``curve``, ``fitted_curve``), never as
text, so ``Module:PerLevel`` and the Calculator gadget read the same fields.
``curve_text`` is the bot's own copy of ``Module:PerLevel``'s ``p.plain``: a
shape is added to both, and to the gadget, or to none.
"""

from __future__ import annotations

import re
from collections.abc import Mapping
from typing import Literal, Self, overload

from pydantic import BaseModel, ConfigDict

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki.cost_formula import folded
from idleonwikibot.core.wiki.numbers import figure
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models._core.common.scaling import Scaling

#: The shapes a per-level fill takes (:data:`CURVES` names the fields each needs).
CurveKind = Literal["add", "addDecay", "decay", "decayMulti", "double", "ceil", "cheaper", "power",
                    "intervalAdd", "addRising", "charm", "formula"]

#: A number a published curve holds: whole where it is whole (``160``, not ``160.0``).
Figure = int | float


class PerLevel(BaseModel):
    """A per-level curve as ``Module:PerLevel`` and the Calculator gadget read it: what
    :func:`curve` and :func:`fitted_curve` make and a row carries. :meth:`published` writes the
    fields set, in this order, the ones at their defaults left out."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    kind: CurveKind
    per: Figure | None = None
    x1: Figure | None = None
    x2: Figure | None = None
    every: Figure | None = None
    base: Figure = 0
    offset: Figure = 0
    counter: str = "level"

    @classmethod
    def from_entry(cls, entry: Mapping[str, Json]) -> Self:
        """A curve as a data page or an export holds it (``{"kind": "add", "per": 2}``)."""
        values: dict[str, Json] = dict(entry)
        return cls.model_validate(values)
    round: str = ""
    formula: str = ""

    def published(self) -> dict[str, str | Figure]:
        """The curve as a data page carries it."""
        out: dict[str, str | Figure] = {"kind": self.kind}
        out |= {name: value for name, value in (("per", self.per), ("x1", self.x1), ("x2", self.x2),
                                                 ("every", self.every)) if value is not None}
        out |= {name: value for name, value in (("base", self.base), ("offset", self.offset)) if value}
        out |= {name: value for name, value, default in (("counter", self.counter, "level"), ("round", self.round, ""),
                                                          ("formula", self.formula, "")) if value != default}
        return out

    def number(self, name: str) -> float:
        """A coefficient the curve's kind needs (:data:`CURVES`), which :func:`curve` checked is set."""
        value = getattr(self, name)
        if value is None:
            raise ValueError(f"a {self.kind!r} curve has no {name}")
        return float(value)


@overload
def whole(number: float) -> Figure: ...
@overload
def whole(number: None) -> None: ...
def whole(number: float | None) -> Figure | None:
    """A price as a number rather than as a float.

    Every cost, increment and index the shop holds is a whole number, and the
    game stores them as floats. Lua writes a float back out with its point on,
    so a price left alone reaches the page as ``160.0``.
    """
    if number is None:
        return None
    value = float(number)
    return int(value) if value.is_integer() else value


def per_level(value: float, base: float = 0) -> str:
    """A game mark filled per level: ``{10 per level}``, or ``{50 + 10 per level}``
    over a base. The notation every generated table uses."""
    return curve_text(curve("add", per=value, base=base))


#: The shapes a per-level fill takes, and the fields each needs. ``Module:PerLevel``
#: writes the same shapes from the same fields, and the wiki's Calculator gadget
#: computes a value from them, so a shape is added in all three places or none.
CURVES: dict[CurveKind, tuple[str, ...]] = {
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
    "formula": (),
}

#: The game's ``addDECAY`` is ``per`` a level up to this level, and slows after it.
ADD_DECAY_KNEE = 50_000


def curve(
    kind: CurveKind,
    *,
    per: float | None = None,
    base: float = 0,
    x1: float | None = None,
    x2: float | None = None,
    every: float | None = None,
    offset: float = 0,
    counter: str = "level",
    round: str = "",
    formula: str = "",
) -> PerLevel:
    """A per-level fill as data: the curve a table publishes in place of its text.

    A data page carries this and never the notation, so the module that draws
    it and the gadget that computes a level's value read the same fields.
    ``counter`` names what the value grows with where it is not the level
    (``tier``, ``rarity``); ``offset`` is added to the counter before it is
    used, for every kind; ``round`` is ``down`` where the game floors the
    value; ``formula`` is the value as a calculator formula over ``L`` and the
    page's fields, where it depends on more than the level (the gadget computes
    from it, the other fields being the value with every field at its least). Fields left at their defaults are left out.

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
    if kind == "formula" and not formula:
        missing.append("formula")
    if missing:
        raise ValueError(f"a {kind!r} curve needs {', '.join(missing)}")
    return PerLevel(kind=kind, **{name: whole(value) for name, value in given.items() if value is not None},
                    base=whole(base), offset=whole(offset), counter=counter, round=round, formula=formula)


def notation_figure(value: float) -> str:
    """A number as a per-level fill writes it.

    Up to ten significant figures, so an exact coefficient (``0.0125``,
    ``1500``) is written in full; a value with more than six is a repeating
    fraction of the game's arithmetic (``16.3333...`` from ``10 * (1 + 19/30)``)
    and is cut to four, never below its whole digits.
    """
    text = figure(value)
    mantissa = text.split("e")[0].lstrip("-").replace(".", "").lstrip("0")
    if len(mantissa) <= 6:
        return text
    whole_digits = len(str(int(abs(value)))) if abs(value) >= 1 else 0
    return f"{float(value):.{max(4, whole_digits)}g}"


def fitted_curve(found: LevelCurve | None) -> PerLevel | None:
    """A curve from a fit of the game's own expression (``models.common.level_curve``).

    None for a constant, which a page writes as its number rather than as a
    curve, and for no fit.
    """
    if found is None or found.kind == "constant":
        return None
    if found.kind == "formula":
        # Written with the bonuses read at none folded away: ``5000 / (1 + 2 * L / 100)``.
        return curve("formula", formula=folded(found.formula), round=found.round)
    return _fitted(found).model_copy(update={"round": found.round, "formula": found.formula})


#: The fitted kinds published with their two coefficients as they are.
TWO_COEFFICIENTS: dict[str, CurveKind] = {"intervalAdd": "intervalAdd", "decayMulti": "decayMulti",
                                          "addRising": "addRising", "charm": "charm"}


def _fitted(found: LevelCurve) -> PerLevel:
    if found.kind in TWO_COEFFICIENTS:
        return curve(TWO_COEFFICIENTS[found.kind], x1=found.x1, x2=found.x2)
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


#: The forms a fill takes from its curve: the value (the game's ``{``), the
#: multiplier ``1 + value / 100`` (its ``}``), and the value rounded up. A
#: curve the game floors writes its value rounded down.
FORMS = ("value", "multi", "up")


def _plural(word: str) -> str:
    """A counter's plural: ``levels``, ``wishes``."""
    return word + ("es" if word.endswith(("s", "sh", "ch", "x")) else "s")


def _counters(one: PerLevel) -> tuple[str, str]:
    """The counter as a factor (``(level − 1)``) and as a term of a sum (``level − 1``).

    The counter is ``level`` or the curve's own ``counter``, plus its ``offset``.
    """
    counter, offset = one.counter, one.offset
    if not offset:
        return counter, counter
    term = f"{counter} {'−' if offset < 0 else '+'} {notation_figure(abs(offset))}"
    return f"({term})", term


def _expression(one: PerLevel, scale: float = 1, lead: float = 0) -> str:
    """The curve's value as an expression, its coefficients times ``scale``.

    ``lead`` is added to a constant part where the curve has one (a multiplier's
    1 folded into ``intervalAdd``'s ``x1``).
    """
    n, kind = notation_figure, one.kind
    counter, term = _counters(one)
    if kind == "formula":
        return readable(one.formula, counter)
    if kind == "intervalAdd":
        start = lead + one.number("x1") * scale
        head = f"{n(start)} + " if start else ""
        if one.offset:
            return f"{head}{n(scale)} × floor({counter} ÷ {n(one.number('x2'))})" if scale != 1 else f"{head}floor({counter} ÷ {n(one.number('x2'))})"
        return f"{head}{n(scale)} per {n(one.number('x2'))} {_plural(one.counter)}"
    if kind in ("add", "addDecay"):
        per, base = one.number("per") * scale, one.base * scale
        return f"{n(base)} + {n(per)} per {counter}" if base else f"{n(per)} per {counter}"
    if kind in ("decay", "decayMulti"):
        x1, base = one.number("x1") * scale, one.base * scale
        decay = f"{n(abs(x1))} × {counter} ÷ ({n(one.number('x2'))} + {term})"
        if base:
            return f"{n(base)} {'−' if x1 < 0 else '+'} {decay}"
        return f"−{decay}" if x1 < 0 else decay
    if kind == "power":
        power, base = f"{n(one.number('per'))}^{counter}", one.base * scale
        return f"{n(base)} × {power}" if base else power
    if kind == "charm":
        x1, x2 = one.number("x1") * scale, one.number("x2") * scale
        return (f"min({n(x1)} + {n(x2)} × {counter} ÷ (50 + {term}), {n(x2)}) + "
                f"{n(x2)} × {counter} ÷ (900 + {term})")
    if kind == "double":
        return f"{n(one.number('per') * scale)} × {counter} × 2^floor({counter} ÷ {n(one.number('every'))})"
    if kind == "cheaper":
        return f"100 × (1 − 1 ÷ (1 + {n(one.number('per') * scale)} × {counter} ÷ 100))"
    if kind == "ceil":
        steps = f"ceil({counter} ÷ {n(one.number('every'))})"
        per = (one.per if one.per is not None else 1) * scale
        return steps if per == 1 else f"{n(per)} × {steps}"
    raise ValueError(f"no per-level curve {kind!r}; the shapes are {sorted(CURVES)}")


def curve_text(one: PerLevel, form: str = "value") -> str:
    """The notation of a curve from :func:`curve`, as ``Module:PerLevel`` writes it.

    ``form`` is the mark the fill stands for (:data:`FORMS`):

    - ``value``: ``{20 per level}``, ``{25 + 2.5 per level}``,
      ``{40 × level ÷ (70 + level)}``, ``{N × level × 2^floor(level ÷ 50)}``,
      ``{ceil(level ÷ 4)}``, ``{100 × (1 − 1 ÷ (1 + 1 × level ÷ 100))}`` (a cost
      cut by a bonus that grows without end, ``cheaper``). A ``decayMulti`` curve is a multiplier already:
      ``{1 + 2.4 × level ÷ (70 + level)}``.
    - ``multi``: ``{1 + 0.1633 per level}``, the value in hundredths over 1.
    - ``up``: ``{ceil(5 × level ÷ (1000 + level))}``, the value rounded up.

    A curve the game floors (``round`` ``down``) writes its value as
    ``{floor(42.5 + 7.5 per level)}``. A ``formula`` curve, a value no shape
    here draws, writes its formula as a reader follows it (:func:`readable`):
    ``{1 + level^0.5 ÷ 100}``, and ``{1 + (…) ÷ 100}`` as a multiplier.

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
    if one.kind == "formula" and form == "multi":
        return "{1 + (" + _expression(one) + ") ÷ 100}"
    if one.kind == "intervalAdd" and form == "multi":
        return "{" + _expression(one, 0.01, lead=1) + "}"
    if one.kind == "decayMulti" or form == "multi":
        scale = 1 if one.kind == "decayMulti" else 0.01
        return "{1 + " + _expression(one, scale) + "}"
    if form == "up":
        return "{ceil(" + _expression(one) + ")}"
    if one.round == "down":
        return "{floor(" + _expression(one) + ")}"
    return "{" + _expression(one) + "}"


def scaling(one: Scaling | None) -> dict[str, str | float | None]:
    """One scaling as its three fields, ``form``, ``x1`` and ``x2``, or three blanks where there is none."""
    if one is None:
        return {"form": "", "x1": None, "x2": None}
    return {"form": one.func, "x1": one.x1, "x2": one.x2}


def scaling_curve(scaling: Scaling | None) -> PerLevel | None:
    """A game scaling as a curve of the level (:func:`fitted_curve`); None for none or a constant."""
    return fitted_curve(LevelCurve.of(scaling))


def inverse_curve(scaling: Scaling | None, of: float | None) -> PerLevel | None:
    """A screen's ``}`` over a decaying scaling: ``of`` less the bonus, by level; None where it writes none."""
    if scaling is None or of is None or scaling.func != "decay" or scaling.x1 is None:
        return None
    return curve("decay", x1=-scaling.x1, x2=scaling.x2, base=float(of))


def members_curve(start: float | None) -> PerLevel | None:
    """A screen's ``]``: the level plus ``start``; None where it writes none."""
    return None if start is None else curve("add", per=1, base=float(start))


def _powered(found: re.Match[str]) -> str:
    """``pow(a, b)`` as ``a^b``, each in brackets where it is a sum."""
    return "^".join(f"({one})" if " " in one else one for one in found.expand(r"\1,\2").split(","))


def readable(formula: str, counter: str = "level") -> str:
    """A formula in the gadget's language as a reader follows it: ``pow(a, b)`` of two plain terms
    is ``a^b`` (each in brackets where it is a sum), ``*``, ``/`` and ``-`` are ``×``, ``÷`` and ``−``,
    ``jsround`` is ``round`` and ``L`` the counter.
    ``Module:PerLevel`` writes a ``formula`` curve the same way."""
    text = re.sub(r"pow\(([^(),]+), ([^(),]+)\)", _powered, formula)
    text = text.replace(" * ", " × ").replace(" / ", " ÷ ").replace(" - ", " − ")
    text = re.sub(r"\bjs(round)\b", r"\1", text)
    return re.sub(r"(?<![A-Za-z0-9_])L(?![A-Za-z0-9_])", counter, text)


def curve_formula(one: LevelCurve) -> str:
    """A curve as a calculator formula of the level ``L``: ``70 * L / (200 + L)`` for ``decay``
    70, 200. Floored where the curve is.

    Raises:
        ValueError: For a curve kind the calculator has no arithmetic for here.
    """
    if one.formula:
        return one.formula
    x1, x2, per, base = (figure(value) for value in (one.x1, one.x2, one.per, one.base))
    written = {
        "constant": base,
        "add": f"{per} * L" if one.base == 0 else f"{base} + {per} * L",
        "decay": f"{x1} * L / ({x2} + L)" if one.base == 0 else f"{base} + {x1} * L / ({x2} + L)",
        "decayMulti": f"1 + {x1} * L / ({x2} + L)",
        "intervalAdd": f"{x1} + floor(L / {x2})",
        "addRising": f"{x1} * L + {x2} * L * (L + 1) / 2",
        "power": f"pow({per}, L)",
    }.get(one.kind)
    if written is None:
        raise ValueError(f"no calculator formula for a {one.kind} curve")
    return f"floor({written})" if one.round == "down" else written


def power_of_ten(per: float, base: float, counter: str) -> PerLevel:
    """``10^(base + per × count)`` as a fill: an amount the game counts in digits, as the amount."""
    return curve("add", per=per, base=base, counter=counter, formula=f"pow(10, {figure(base)} + {figure(per)} * L)")
