"""The Royal Armory's descriptions with the game's marks filled, and what they mean.

The Armory screen fills an upgrade's text itself (see
:class:`~idleonwikibot.models.world7.armory_fills.ArmoryFills`):

- `{` is the upgrade's bonus, its level times its value per level: drawn
  ``{4 per level}``.
- `}` is one plus the bonus in hundredths: drawn ``{1 + 0.04 per level}``.
- `$` is computed per row. Where it follows the upgrade's own level it is
  drawn the same way (``{50 + 10 per level}``); where it is a constant it is the
  constant, through ``{{Numdisplay}}`` or, for a chance, ``{{Chancedisplay}}``;
  where it follows another upgrade it is drawn ``X`` and a line under the
  description names that upgrade and its step.

**A phrase that reports the player's own state is cut**, from where it starts
to the end of its line: *Total Bonus*, *Currently giving*, *Next Unit*. The
wiki has no save to fill them from, and each is explained instead.

Each `$` row's formula below is the game's, written with the constants the code
fact holds; a row the screen fills and this module has no formula for is a
build that moved, and raises.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from typing import Any

from idleonwikibot.models.misc.tiered_upgrade import ArmoryUpgrade
from idleonwikibot.models.world7.armory_fills import ArmoryFills

#: Phrases the screen fills from a save. Cut from where they start to the end
#: of their line.
SAVED = ("Total Bonus", "Currently giving", "Next Unit")


def figure(value: float) -> str:
    """A number as the per-level notation writes it: up to ten significant figures."""
    return f"{float(value):.10g}"


def per(value: float, base: float = 0) -> str:
    """``{10 per level}``, or ``{50 + 10 per level}`` over a base."""
    if base:
        return "{" + f"{figure(base)} + {figure(value)} per level" + "}"
    return "{" + f"{figure(value)} per level" + "}"


def amount(value: float) -> str:
    return "{{Numdisplay|" + figure(value) + "}}"


def chance(value: float) -> str:
    """A probability through ``{{Chancedisplay}}``, written out in full."""
    return "{{Chancedisplay|" + f"{float(value):.15f}".rstrip("0").rstrip(".") + "}}"


@dataclass
class Filled:
    """One upgrade's text as the table draws it."""

    #: The game's text with `{`, `}` and `$` filled; `@` is still a line break.
    bonus: str
    #: Lines drawn small under it, saying what a value follows.
    explain: list[str] = field(default_factory=list)
    #: Kingdom Sovereignty's recruits by level, for its own table.
    units: list[dict[str, Any]] = field(default_factory=list)


@dataclass
class Shelves:
    """The Armory's rows, so one row's explanation can name another's."""

    rows: list[ArmoryUpgrade]

    def value(self, row: int) -> float:
        return float(self.rows[row].value)

    def named(self, row: int) -> str:
        one = self.rows[row]
        shelf = f" (shelf {int(one.shelf) + 1})" if one.shelf is not None else ""
        return f"{one.name}{shelf}"


def without_saved(text: str) -> str:
    """The text with every save-filled phrase cut to the end of its line."""
    lines = []
    for line in text.split("@"):
        cut = min((line.find(one) for one in SAVED if one in line), default=-1)
        kept = line[:cut].rstrip() if cut >= 0 else line
        if kept.strip():
            lines.append(kept)
    return "@".join(lines)


Rule = Callable[[ArmoryFills, Shelves, ArmoryUpgrade, int], Filled | str]


def _rank_rate(fills: ArmoryFills, shelves: Shelves, one: ArmoryUpgrade, row: int) -> str:
    """A rank-EXP unit's rate: `BarExpRate_Base`, one plus the unit's bonus in hundredths."""
    unit = fills.rate_units[fills.rank_exp_rows.rate[row - fills.rank_exp_rows.first]]
    if fills.unit_rows.get(str(unit)) != row:
        raise ValueError(f"Armory row {row}: its rate reads unit {unit}, not its own bonus")
    return per(shelves.value(row) / 100, 1)


def _peacetime(fills: ArmoryFills, shelves: Shelves, one: ArmoryUpgrade, row: int) -> Filled:
    unit = fills.rate_units[fills.peacetime_rate]
    source = fills.unit_rows[str(unit)]
    share = 1 / float(fills.peacetime_divisor)
    step = shelves.value(source) / 100 * share
    return Filled("X", [f"X is {figure(share)} EXP/hr, plus {figure(step)} per level of "
                        f"{shelves.named(source)}."])


def _marbles(fills: ArmoryFills, shelves: Shelves, one: ArmoryUpgrade, row: int) -> Filled:
    return Filled(chance(1 / float(fills.marble_base)),
                  [f"Each level makes Marbles {figure(shelves.value(row))}% more likely."])


def _parchments(fills: ArmoryFills, shelves: Shelves, one: ArmoryUpgrade, row: int) -> Filled:
    surplus = fills.surplus_row
    return Filled(chance(float(fills.parchment_chance)),
                  [f"{shelves.named(surplus)} makes Parchments "
                   f"{figure(shelves.value(surplus))}% more likely per level."])


def _recycling(fills: ArmoryFills, shelves: Shelves, one: ArmoryUpgrade, row: int) -> Filled:
    cap = float(fills.recycle_cap) * 100
    reach = shelves.value(row) * int(one.max_level)
    return Filled(per(shelves.value(row)), [f"At most {figure(cap)}%."] if reach > cap else [])


def _support(fills: ArmoryFills, shelves: Shelves, one: ArmoryUpgrade, row: int) -> Filled:
    base = float(fills.support_base)
    boost = fills.support_row
    multi = figure(1 + base / 100)
    return Filled(f"{multi}x EXP & {multi}x Collection Rate!",
                  [f"{shelves.named(boost)} adds "
                   f"{figure(base * shelves.value(boost) / 100 / 100)}x to each per level."])


def _savage(fills: ArmoryFills, shelves: Shelves, one: ArmoryUpgrade, row: int) -> Filled:
    boost = fills.savage_row
    return Filled(amount(float(fills.savage_base)),
                  [f"{shelves.named(boost)} multiplies it by "
                   f"{per(shelves.value(boost) / 100, 1)}."])


def _militia(fills: ArmoryFills, shelves: Shelves, one: ArmoryUpgrade, row: int) -> Filled:
    mighty = fills.militia_row
    rate = float(fills.militia_base)
    return Filled(amount(rate), [f"{shelves.named(mighty)} adds "
                                 f"{amount(rate * shelves.value(mighty) / 100)} per level."])


def _units(fills: ArmoryFills, shelves: Shelves, one: ArmoryUpgrade, row: int) -> Filled:
    units = fills.units
    table = [
        {"level": level + 1, "unit": units.kinds[kind], "world": world}
        for level, (kind, world) in enumerate(zip(units.kind_by_level, units.world_by_level, strict=True))
    ]
    if len(table) != units.all_recruited:
        raise ValueError(f"Armory row {row}: {len(table)} recruits, {units.all_recruited} levels")
    return Filled("", units=table)


def _rank_step(fills: ArmoryFills, shelves: Shelves, one: ArmoryUpgrade, row: int) -> Filled:
    line = fills.rank_line
    step = shelves.value(row)
    most = int(one.max_level)
    first = line.step_from - step
    return Filled(line.text.replace("_", " "),
                  [f"X is {figure(first)} at level 1 and falls by {figure(step)} each level, "
                   f"to {figure(line.step_from - step * most)} at level {most}."])


def _outposting(fills: ArmoryFills, shelves: Shelves, one: ArmoryUpgrade, row: int) -> Filled:
    choice = fills.outposting
    lines = [f"{name}: 1 + {figure(most)} × N ÷ ({choice.half} + N)x"
             for name, most in zip(choice.names, choice.most, strict=True)]
    lines.append(f"N is the outposts built less {choice.outposts_offset}, at least 1. "
                 "One choice is active at a time.")
    return Filled("", lines)


#: Each `$` row's formula, by the upgrade's row. Rows whose `$` sits in a cut
#: phrase (the Global Decrees, Experiential Triumph, Tip-Top) need none.
RULES: Mapping[int, Rule] = {
    0: lambda f, s, o, r: amount(float(f.grade_bonus)),
    1: lambda f, s, o, r: per(s.value(r) / 100, 1 + float(f.purify_base) / 100),
    17: _peacetime,
    19: lambda f, s, o, r: per(s.value(r), float(f.worker_base)),
    21: lambda f, s, o, r: per(s.value(r), float(f.guard_base)),
    23: lambda f, s, o, r: per(float(f.militia_base) * s.value(r) / 100, float(f.militia_base)),
    37: _parchments,
    39: lambda f, s, o, r: per(s.value(r)),
    40: _recycling,
    41: _marbles,
    42: _support,
    44: _savage,
    68: _units,
    71: _rank_step,
    79: _outposting,
}


def _rule(fills: ArmoryFills, row: int) -> Rule | None:
    if row in RULES:
        return RULES[row]
    for low, high in fills.ranges:
        if low <= row <= high:
            return _rank_rate if low == fills.rank_exp_rows.first else _militia
    return None


def filled(fills: ArmoryFills, shelves: Shelves, row: int) -> Filled:
    """Row ``row``'s text with its marks filled, and what its values follow.

    Raises:
        ValueError: If the text still holds `$` after the cut and the screen
            fills it by a formula this module does not hold.
    """
    one = shelves.rows[row]
    text = without_saved(str(one.description))
    value = shelves.value(row)
    text = text.replace("{", "\0").replace("}", "\1")
    # The rule is chosen on the game's own text: Compounding Outposting's and
    # Kingdom Sovereignty's `$` sit in a phrase the cut removes, and each is
    # explained in its place.
    rule = _rule(fills, row) if "$" in str(one.description) else None
    if rule is None and "$" in text:
        raise ValueError(f"Armory row {row} ({one.name}) fills $ by no known formula")
    got = rule(fills, shelves, one, row) if rule is not None else None
    dollar = got if isinstance(got, str) else (got.bonus if got else "")
    if dollar.startswith("{{Chancedisplay"):
        # The template draws the whole "1 in N".
        text = text.replace("1 in $", "$")
    text = (text.replace("$", dollar).replace("\0", per(value))
            .replace("\1", per(value / 100, 1)))
    result = got if isinstance(got, Filled) else Filled(text)
    result.bonus = without_saved(text).rstrip(" @")
    return result
