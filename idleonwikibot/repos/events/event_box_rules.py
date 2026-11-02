"""What an event box's leaves say beyond one roll: read before the leaves are folded.

`EventBoxFacts` gives one leaf per path through a box's opening code. Some of a
leaf's conditions are not about the roll at all, and are stated once on the
page rather than folded into the table:

- **Opening conditions**: the box cannot be opened in the Colosseum, or on a
  map (``166!=CurrentMap``, The Rift), and must be held. Every leaf carries
  them; they become a line, kept as the scene or the map's number. An
  unlabelled flag (``NONdummies[46]``) is left off the page.
- **A replacing prize** whose chance moves with the count opened
  (`EventBoxOutcome.rare`): its leaves are dropped, and every other leaf of a
  draw range is one row at the range's whole chance. The page draws the rule
  and its chance at real counts.
- **A once-per-account bonus while the event runs** (``.5>OptionsListAccount
  [67]``, set to 2 when given): its leaves become a line.
- **An override roll** after the main one (``.99<randomFloat()`` making any
  outcome a Golden Gift): its leaves become a line; the others keep their true
  chances, already the other 99 in 100. One that applies at some counts only
  stays in the table, whose bands by count already state it.
- **A spawned monster** in place of an item: a spawn table, with the monster's
  HP and EXP as the code computes them from the character's level.
- **A dead branch** (a draw range the roll never reaches, chance 0) is dropped.
- **A box that spawns and gives** (the 2021 Beach Oyster: 1 to 3 monsters, each
  rolled afresh, and a pearl) holds every combination of its rolls as a leaf.
  Where the rolls are independent -- every combination's chance is the product
  of its parts' -- it is three tables: how many spawn, which, and the item.
  Rolls that are not independent are refused (`Classified.tangled`).

An item the code builds from a number (``"EquipmentHats"+Math.round(86+
randomInt(0,2))``) is read as the family it names. Anything else stays for the
table, which refuses a condition it cannot fold.
"""

from __future__ import annotations

import re
from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any

from idleonwikibot.models.events.event_box_outcome import BoxRarePrize, EventBoxOutcome
from idleonwikibot.models.events.event_box_table import BoxOpening

_V = r"[\w$]+"

SCENE = re.compile(rf'^-1=={_V}\.getCurrentSceneName\(\)\.indexOf\("(?P<scene>\w+)"\)$')
MAP = re.compile(rf'^(?P<map>\d+)!={_V}(?:\.{_V})*\.getGameAttribute\("CurrentMap"\)$')
HELD = re.compile(r"^1<=\(?c\.asNumber\((?:[\w$]+|.*\"ItemQuantity\".*)\)\)?$")
FLAG = re.compile(rf'^1!={_V}(?:\.{_V})*\.getGameAttribute\("NONdummies"\)\[\d+\]$')
RARE_CHANCE = re.compile(rf"^(?P<neg>!\()?\(?\d+>{_V}\.randomInt\(1,0\|Math\.max\(")
ELIGIBLE = re.compile(rf"^(?P<neg>!\()?{_V}\)?$")
ONE_IN = re.compile(rf"^(?P<neg>!\()?1=={_V}\.randomInt\(1,(?P<n>[\d.e]+)\)\)?$")
EVENT_ON = re.compile(rf'^(?:!\()?"On"==""\+{_V}\._customBlock_eventStatus\(\)\)?$')
ONCE = re.compile(rf"^(?P<neg>!\()?\.5>\(c\.asNumber\({_V}\)\)\)?$")
OVERRIDE = re.compile(r"^(?P<neg>!\()?\.(?P<odds>\d+)<c\.randomFloat\(\)\)?$")
FAMILY = re.compile(
    r'^"(?P<family>\w+)"\+Math\.round\((?P<base>\d+)\+[\w$]+\.randomInt\((?P<low>\d+),(?P<high>\d+)\)\)$'
)

#: Whether an id is a monster's, which a spawning leaf names.
IsMonster = Callable[[str], bool]


@dataclass
class Classified:
    """A box's leaves for the table, and what is stated beside it."""

    rows: list[EventBoxOutcome]
    opening: list[BoxOpening] = field(default_factory=list)
    rare: dict[str, Any] | None = None
    once: list[EventBoxOutcome] = field(default_factory=list)
    #: Whether the once-per-account bonus is given only while the event runs.
    once_while_event: bool = False
    override: dict[str, Any] | None = None
    spawns: list[EventBoxOutcome] = field(default_factory=list)
    #: How many monsters spawn, ``{"count", "chance"}``, where the code draws it.
    spawn_counts: list[dict[str, Any]] = field(default_factory=list)
    #: Why the leaves cannot be stated as tables, where they cannot.
    tangled: str | None = None


def classify(rows: list[EventBoxOutcome], is_monster: IsMonster) -> Classified:
    """``rows`` sorted into the table's leaves and the lines stated beside it.

    Args:
        rows: One box's leaves.
        is_monster: Whether an id is a monster in the box's own build.
    """
    if any(row.spawns and row.item is not None and row.monster is not None for row in rows):
        return _spawns_and_gives(rows)
    out = Classified(rows=[])
    opening: dict[str, BoxOpening] = {}
    rare = next((row.rare for row in rows if row.rare is not None), None)
    # An override that applies at some counts only (the 2024 Summer Cooler's
    # Golden Oyster below 1,400) is left in the table, as bands by count.
    folded = not any(
        any(OVERRIDE.match(pick) for pick in row.picks) and row.account_tests
        for row in rows
    )
    places: dict[str, float] = {}
    ordinary: list[tuple[str, EventBoxOutcome]] = []
    for row in rows:
        row = _family(row)
        if not float(row.chance or 0):
            continue
        states = []
        for state in row.states:
            guard = _opening(state)
            if guard is None:
                states.append(state)
            elif guard is not _HELD:
                opening[repr(guard)] = guard
        kind, kept_states, kept_picks, branch = _kind(row, states, rare, folded)
        if kind == "override":
            out.override = out.override or _override(row)
            continue
        place = repr(([(r.start, r.stop) for r in row.ranges], kept_picks, kept_states))
        if not branch:
            # A flag or the event's state is a branch with no chance of its own:
            # both sides carry the whole draw range, so one side is summed.
            places[place] = places.get(place, 0.0) + float(row.chance or 0)
        if kind == "rare":
            continue
        if kind == "once":
            if _what(row) not in {_what(one) for one in out.once}:
                out.once.append(row)
            out.once_while_event = out.once_while_event or any(
                EVENT_ON.match(one) for one in row.states
            )
            continue
        stripped = row.model_copy(update={"states": kept_states, "picks": kept_picks})
        monster = str(row.monster or row.item)
        if row.spawns and is_monster(monster):
            out.spawns.append(stripped)
            continue
        ordinary.append((place, stripped))
    seen: set[tuple[str, str]] = set()
    for place, row in ordinary:
        key = (place, _what(row))
        if key in seen:
            continue
        seen.add(key)
        whole = (
            places.get(place, float(row.chance or 0))
            if rare is not None or out.once
            else float(row.chance or 0)
        )
        out.rows.append(row.model_copy(update={"chance": whole}))
    out.opening = list(opening.values())
    out.rare = _rare(rare) if rare is not None else None
    return out


def _spawns_and_gives(rows: list[EventBoxOutcome]) -> Classified:
    """A box whose every leaf spawns a monster and gives an item, as three tables."""
    out = Classified(rows=[])
    opening: dict[str, BoxOpening] = {}
    live: list[EventBoxOutcome] = []
    for row in rows:
        if not float(row.chance or 0):
            continue
        if not (row.spawns and row.item is not None and row.monster is not None):
            out.tangled = f"leaf {row.index} does not both spawn and give"
            return out
        for state in row.states:
            guard = _opening(state)
            if guard is None:
                out.tangled = f"leaf {row.index}: a condition other than opening: {state}"
                return out
            if guard is not _HELD:
                opening[repr(guard)] = guard
        live.append(row)
    parts = ("item", "monster", "spawn_count")
    marginal: dict[str, dict[Any, float]] = {part: {} for part in parts}
    joint: dict[tuple[Any, ...], float] = {}
    for row in live:
        chance = float(row.chance or 0)
        key = tuple(getattr(row, part) for part in parts)
        joint[key] = joint.get(key, 0.0) + chance
        for part, value in zip(parts, key, strict=True):
            marginal[part][value] = marginal[part].get(value, 0.0) + chance
    combinations = 1
    for part in parts:
        combinations *= len(marginal[part])
    total = sum(joint.values())
    if abs(total - 1) > 1e-6 or len(joint) != combinations:
        out.tangled = "its rolls do not cover every combination"
        return out
    for key, chance in joint.items():
        product = 1.0
        for part, value in zip(parts, key, strict=True):
            product *= marginal[part][value]
        if abs(chance - product) > 1e-9:
            out.tangled = f"its rolls are not independent: {key}"
            return out
    cleared: dict[str, Any] = {"ranges": [], "picks": [], "states": [], "account_tests": []}
    for item, chance in marginal["item"].items():
        first = next(row for row in live if row.item == item)
        out.rows.append(
            first.model_copy(
                update={**cleared, "chance": chance, "monster": None, "spawns": False, "spawn_count": None}
            )
        )
    for monster, chance in marginal["monster"].items():
        first = next(row for row in live if row.monster == monster)
        out.spawns.append(
            first.model_copy(update={**cleared, "chance": chance, "item": None, "spawn_count": None})
        )
    if list(marginal["spawn_count"]) != [None]:
        out.spawn_counts = [
            {"count": count, "chance": chance}
            for count, chance in sorted(marginal["spawn_count"].items(), key=lambda one: one[0] or 0)
        ]
    out.opening = list(opening.values())
    return out


def _what(row: EventBoxOutcome) -> str:
    return str(row.item or f"{row.family}:{row.family_low}-{row.family_high}")


def _family(row: EventBoxOutcome) -> EventBoxOutcome:
    """An item built from a number, read as the family it names."""
    if row.item_computed is None:
        return row
    found = FAMILY.match(row.item_computed)
    if found is None:
        return row
    base = int(found["base"])
    return row.model_copy(
        update={
            "item_computed": None,
            "family": found["family"],
            "family_low": base + int(found["low"]),
            "family_high": base + int(found["high"]),
        }
    )


#: A condition on opening the box that a page leaves off: the box held, or an
#: unlabelled flag.
_HELD = BoxOpening()


def _opening(state: str) -> BoxOpening | None:
    """A condition on opening the box; `_HELD` to leave it off; None if not one."""
    found = SCENE.match(state)
    if found:
        return BoxOpening(scene=found["scene"])
    found = MAP.match(state)
    if found:
        return BoxOpening(map=int(found["map"]))
    if HELD.match(state) or FLAG.match(state):
        return _HELD
    return None


def _kind(
    row: EventBoxOutcome, states: list[str], rare: BoxRarePrize | None, folded: bool
) -> tuple[str, list[str], list[str], bool]:
    """``ordinary``, ``rare``, ``once`` or ``override``, the states and picks that
    stay, and whether the leaf sits on the side of a flag or the event's state
    that is not summed (the flag set, the event on)."""
    kind = "ordinary"
    branch = False
    kept_states: list[str] = []
    for state in states:
        if rare is not None and (match := RARE_CHANCE.match(state)):
            if not match["neg"] and row.item == rare.item:
                kind = "rare"
            continue
        if rare is not None and (match := ELIGIBLE.match(state)):
            branch = branch or not match["neg"]
            continue
        if EVENT_ON.match(state):
            branch = branch or not state.startswith("!(")
            continue
        if (match := ONCE.match(state)) is not None:
            if not match["neg"]:
                kind = "once"
                branch = True
            continue
        kept_states.append(state)
    kept_picks: list[str] = []
    for pick in row.picks:
        if (
            rare is not None
            and (match := ONE_IN.match(pick))
            and int(float(match["n"])) == rare.one_in
        ):
            continue
        if folded and (match := OVERRIDE.match(pick)) is not None:
            if not match["neg"]:
                kind = "override"
            continue
        kept_picks.append(pick)
    return kind, kept_states, kept_picks, branch


def _override(row: EventBoxOutcome) -> dict[str, Any]:
    odds = next(
        found for pick in row.picks if (found := OVERRIDE.match(pick)) is not None
    )
    above = float("." + odds["odds"])
    return {"item": row.item, "one_in": round(1 / (1 - above))}


def _rare(rare: BoxRarePrize) -> dict[str, Any]:
    """The replacing prize's rule, and its chance at real counts."""

    def chance(count: int) -> float:
        draws = max(
            int(float(rare.base) - float(rare.step) * count), int(float(rare.floor))
        )
        return min(rare.hits, draws) / draws

    eligible = range(rare.every, rare.below, rare.every)
    certain = next((count for count in eligible if chance(count) >= 1), None)
    shown = [
        rare.every,
        *(n for n in (50, 100, 150, 200, 300, 500) if n % rare.every == 0),
    ]
    limit = certain if certain is not None else rare.below
    at = sorted({n for n in shown if n < limit} | ({certain} if certain else set()))[:5]
    return {
        "item": rare.item,
        "every": rare.every,
        "below": rare.below,
        "oneIn": rare.one_in,
        "hits": rare.hits,
        "base": float(rare.base),
        "step": float(rare.step),
        "floor": float(rare.floor),
        "adds": rare.adds,
        "certainFrom": certain,
        "at": [{"count": n, "chance": chance(n)} for n in at],
        "afterWon": chance(rare.below + rare.adds) / rare.one_in,
    }


def without_event(rows: list[EventBoxOutcome]) -> list[EventBoxOutcome]:
    """The leaves a box gives when no event runs: those that need the event are
    dropped."""
    return [
        row for row in rows
        if not any(EVENT_ON.match(state) and not state.startswith("!") for state in row.states)
    ]
