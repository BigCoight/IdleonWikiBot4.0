"""A bonus's curve: read from its system's scaling or its screen fills."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

from idleonwikibot.core.wiki.curves import curve, fitted_curve, scaling_curve
from idleonwikibot.core.wiki.row_patterns import field_at as _field
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos.world_5.the_caverns.fountain.fountain_upgrade_fill_repo import (
    FountainUpgradeFillRepo,
    upgrade_key,
)
from idleonwikibot.subjects.all_systems.bonus_systems import System


@dataclass(frozen=True, slots=True)
class Fill:
    """Where a system's screen fills are held: the fill repository, how a fill
    row is keyed, how the system's row is keyed the same way, and which of the
    fill's curves stands for which mark (``curve`` for ``{``, ``dollarCurve``
    for ``$``)."""

    repository: type[Repository[Any]]
    fill_key: Callable[[Any], tuple[int, ...]]
    row_key: Callable[[dict[str, Any], int], tuple[int, ...]]
    marks: dict[str, str]


#: The fill repositories the systems' own pages read, each joined by the key its
#: repository publishes (`caverns/workshop.py` joins the fountain's the same way).
FILLS: dict[str, Fill] = {
    "FountainUpgradeRepo": Fill(FountainUpgradeFillRepo, upgrade_key,
                                 lambda row, at: (int(row.get("group", 0)), int(row.get("index", 0))),
                                 {"dollarCurve": "curve"}),
}


def fill_curves(source: Source, repository: str, row: dict[str, Any], at: int,
                 held: dict[str, dict[tuple[int, ...], Any]]) -> dict[str, dict[str, Any]]:
    """The row's curves from its system's fill repository, by mark."""
    fill = FILLS.get(repository)
    if fill is None:
        return {}
    if repository not in held:
        held[repository] = {fill.fill_key(one): one for one in source.repo(fill.repository).as_list}
    found = held[repository].get(fill.row_key(row, at))
    out = {}
    for mark, field in fill.marks.items():
        drawn = fitted_curve(getattr(found, field, None)) if found is not None else None
        if drawn is not None:
            out[mark] = drawn
    return out


def _counter(system: System, row: dict[str, Any], slot: int | None) -> str:
    """What the row's curve grows with: the system's counter, on the rows
    ``mark_where`` names where it names some, else the level."""
    if system.counter == "level":
        return "level"
    field, _, value = system.mark_where.partition("=")
    if system.mark_where and str(_field(row, field, slot)) != value:
        return "level"
    return system.counter


def row_curve(system: System, row: dict[str, Any], slot: int | None,
           source: Source | None = None, text: str = "") -> dict[str, Any] | None:
    """The row's per-level curve: a scaling, or a number a level.

    ``a,b`` picks the path by the slot (a talent's first or second scaling).
    """
    paths = [one.strip() for one in system.curve.split(",") if one.strip()]
    if not paths:
        return None
    if all("@" in one for one in paths):
        # The curve of the mark whose text the term reads (a god's passive or blessing).
        picked = [one.split("@")[0] for one in paths if row.get(one.split("@")[1]) == text]
        if not picked:
            return None
        path = picked[0]
    else:
        path = paths[slot] if len(paths) > 1 and slot is not None and slot < len(paths) else paths[0]
    found = _field(row, path, slot)
    # The repository's own curve for the row (``BonusCurved.bonus_curve``).
    if isinstance(found, dict) and "kind" in found:
        held = fitted_curve(LevelCurve.model_validate(found))
        if held is not None and _counter(system, row, slot) != "level":
            held["counter"] = _counter(system, row, slot)
        if held is not None and system.offset:
            held["offset"] = system.offset
        return held
    if isinstance(found, int | float) and not isinstance(found, bool) and found:
        start = _field(row, system.base, slot) if system.base else None
        base = float(start) if isinstance(start, int | float) and not isinstance(start, bool) else 0
        made: dict[str, Any] | None = curve("add", per=float(found), base=base)
    elif isinstance(found, dict) and found.get("x1") is not None:
        func, x1, x2 = str(found.get("func", "")), float(found["x1"]), float(found.get("x2") or 0)
        made = scaling_curve(func, x1, x2)
        # The game's `intervalAdd` is x1 + floor(level / x2) (ArbitraryCode5Inputs),
        # which Module:PerLevel draws though the shared reading leaves it out.
        if made is None and func == "intervalAdd" and x2:
            made = curve("intervalAdd", x1=x1, x2=x2)
    else:
        return None
    if made is not None and _counter(system, row, slot) != "level":
        made["counter"] = _counter(system, row, slot)
    return made


#: How a bonus grows with its level, by the kind of the game's scaling its curve
#: is read from (``LevelCurve.kind``); a fitted curve that matches none has none.
GROWTH = {
    "constant": "Flat", "add": "Linear", "intervalAdd": "Stepped", "ceil": "Stepped",
    "decay": "Diminishing", "decayMulti": "Diminishing", "cheaper": "Diminishing", "charm": "Diminishing",
    "addDecay": "Diminishing", "addRising": "Accelerating", "double": "Accelerating", "power": "Accelerating",
}
