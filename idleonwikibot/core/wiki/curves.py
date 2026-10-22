"""Per-level fills as data, and the notation they are written in.

A table publishes a fill as its curve (``curve``, ``fitted_curve``), never as
text, so ``Module:PerLevel`` and the Calculator gadget read the same fields.
``curve_text`` is the bot's own copy of ``Module:PerLevel``'s ``p.plain``: a
shape is added to both, and to the gadget, or to none.
"""

from __future__ import annotations

from typing import Any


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
    formula: str = "",
) -> dict[str, Any]:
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
    if formula:
        out["formula"] = formula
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
    if getattr(found, "formula", ""):
        drawn["formula"] = found.formula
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
