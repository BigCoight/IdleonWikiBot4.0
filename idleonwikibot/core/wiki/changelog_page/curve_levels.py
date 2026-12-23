"""A changed curve's value at a few levels, beside the curve, so a nerf or a buff reads at a glance.

A row one of whose curves changed gains one line: ``At level 100 · 1,000``, the old curve's values before and the
new one's after. The levels are :data:`LEVELS` below the row's own most level, then that level; the first is always
said, the others only where the two differ. A curve that cannot be worked at a level says none.
"""

from __future__ import annotations

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki import template
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models._core.common.scaling import Scaling
from idleonwikibot.models._core.formula import UnknownFormula
from idleonwikibot.models.enemies.numbers import positional
from idleonwikibot.overrides.constants import wiki_choice

#: One most curves reach, then each power of ten to past the level the game's ``addDECAY`` slows at.
LEVELS = wiki_choice((100, 1_000, 10_000, 100_000), why="where a nerf or a buff shows, near and far")
#: What the line's label starts with.
AT_LEVEL = "At level"
#: The fields an exported curve always holds.
CURVE_FIELDS = frozenset({"kind", "per", "base", "every"})

type Curve = LevelCurve | Scaling


def _curve(value: Json) -> Curve | None:
    """A curve of the level alone: no constant, and none a calculator works from more than the level."""
    if not isinstance(value, dict):
        return None
    if value.keys() >= CURVE_FIELDS:
        return None if value["kind"] == "constant" or value.get("formula") else LevelCurve.from_entry(value)
    return Scaling.from_entry(value) if isinstance(value.get("func"), str) else None


def _curves(row: Json) -> dict[str, Curve]:
    """The row's curves by where they are, on the row or one field down, a built curve before the game's columns."""
    found: dict[str, Curve] = {}
    for name, value in row.items() if isinstance(row, dict) else ():
        if (one := _curve(value)) is not None:
            found[name] = one
        elif isinstance(value, dict):
            found |= {f"{name}.{under}": one for under, inner in value.items() if (one := _curve(inner)) is not None}
    built = {name: one for name, one in found.items() if isinstance(one, LevelCurve)}
    return {**built, **found}


def _levels(row: Json) -> list[int]:
    most = row.get("maxLevel") if isinstance(row, dict) else None
    if not isinstance(most, int) or isinstance(most, bool) or most <= 0:
        return list(LEVELS)
    return [*(one for one in LEVELS if one < most), most]


def _multiplies(row: Json) -> bool:
    """Whether the row's texts draw its curve only as the multiplier it makes (``}x``)."""
    texts = [value for value in row.values() if isinstance(value, str)] if isinstance(row, dict) else []
    return any("}" in one for one in texts) and not any("{" in one for one in texts)


def _said(curve: Curve, level: int, multiplies: bool) -> str:
    value = curve.at(level)
    return template.inline("Numdisplay", positional(1 + value / 100 if multiplies else value))


def level_line(old: Json, new: Json) -> dict[str, Json] | None:
    """The line of the first curve ``old`` and ``new`` hold differently, or ``None`` where none changed."""
    before, after = _curves(old), _curves(new)
    where = next((one for one in after if one in before and before[one] != after[one]), None)
    if where is None:
        return None
    multiplies = _multiplies(new)
    read: list[tuple[int, str, str]] = []
    for level in _levels(new):
        try:
            read.append((level, _said(before[where], level, multiplies), _said(after[where], level, multiplies)))
        except (OverflowError, UnknownFormula, ZeroDivisionError, ValueError):
            break
    shown = [one for at, one in enumerate(read) if at == 0 or one[1] != one[2]]
    if all(was == now for _, was, now in shown):
        return None
    return {
        "label": f"{AT_LEVEL} {' · '.join(f'{level:,}' for level, _, _ in shown)}",
        "before": " · ".join(was for _, was, _ in shown), "after": " · ".join(now for _, _, now in shown),
    }
