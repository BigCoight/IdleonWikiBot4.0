"""An event box's loot table, for an ordinary box, from one build's opening code.

`EventBoxRepo` gives one row per leaf of the box's branch: an outcome and every
condition on the way to it. A page wants one row per draw range, so the leaves
are folded:

- **A milestone** is an outcome given in place of the roll at a count of boxes
  opened: every leaf that sets the box's counter (the 400th Cropfall Basket's
  nametag sets it to 1001), or an outcome whose count band is bounded and which
  every draw range gives. It is listed once, above the table, with its band and
  whether it can happen once.
- **The ordinary counts** are the counts a box can read outside every milestone.
  A milestone that moves the counter past its own band leaves the counts between
  unreachable: after the 400th basket the count reads 1002.
- **Every other leaf** is cut to the ordinary counts and dropped where nothing
  is left. The leaves of one draw range and one item are one row; a quantity
  that differs by count is kept as bands, and a row whose item is given at only
  some counts keeps its bands too.

**Refused rather than guessed:** a leaf behind a condition other than the
counter (a map, a second slot), a quantity or item the code computes, and a
counter raised after the roll. Each is an error naming the box and the leaf.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.events import counts
from idleonwikibot.core.wiki.subjects.events.box_rules import classify
from idleonwikibot.core.wiki.subjects.events.counts import Span
from idleonwikibot.models.misc.event_box_outcome import EventBoxOutcome
from idleonwikibot.repos.misc.event_box_repo import EventBoxRepo
from idleonwikibot.repos.overrides import load


class BoxRefused(ValueError):
    """A box whose leaves this cannot fold without guessing."""


@dataclass(frozen=True)
class _Leaf:
    """One leaf, its counts, and what it hands out."""

    outcome: EventBoxOutcome
    spans: list[Span]
    #: The draw range and random picks it sits behind.
    place: str
    #: The item, or the family, it hands out.
    what: str


def box_table(edition: Source, names: Source, box: str) -> dict[str, Any]:
    """The loot table of ``box`` as ``edition``'s code opens it.

    Args:
        edition: The build the edition ran in.
        names: The build whose names a page prints.
        box: The box's item id.

    Raises:
        BoxRefused: See the module's docstring.
    """
    rows = [row for row in edition.repo(EventBoxRepo).as_list if row.box == box]
    if not rows:
        raise BoxRefused(f"{box}: no outcome in {edition.version.version}")
    counter = rows[0].counter
    if counter is not None and not counter.before_roll:
        raise BoxRefused(f"{box}: its counter is raised after the roll")
    slot = counter.slot if counter is not None else None
    sorted_out = classify(rows, names, edition)
    if sorted_out.tangled is not None:
        raise BoxRefused(f"{box}: {sorted_out.tangled}")
    leaves = [_leaf(box, row, slot) for row in sorted_out.rows]
    milestones, ordinary = _milestones(box, leaves, slot) if leaves else ([], counts.EVERY)
    table = [_row(names, box, group, ordinary) for group in _grouped(leaves, milestones)]
    out: dict[str, Any] = {
        "box": names.item_name(box),
        "boxId": box,
        "milestones": [_milestone(names, one, slot) for one in milestones],
        "rows": [row for row in table if row is not None],
    }
    if sorted_out.opening:
        out["notOpened"] = sorted_out.opening
    if sorted_out.rare is not None:
        rare = dict(sorted_out.rare)
        out["rare"] = {**rare, **_named(names, str(rare.pop("item")), rows[0])}
    if sorted_out.once:
        out["oncePerAccount"] = [
            {"items": _items(names, one), **_quantity(one)} for one in sorted_out.once
        ]
        out["onceWhileEvent"] = sorted_out.once_while_event
    if sorted_out.override is not None:
        out["override"] = {
            **_named(names, str(sorted_out.override["item"]), rows[0]),
            "oneIn": sorted_out.override["one_in"],
        }
    if sorted_out.spawns:
        out["spawns"] = [
            {
                "id": str(one.monster or one.item),
                "name": names.enemy_name(str(one.monster or one.item)),
                "chance": float(one.chance or 0),
            }
            for one in sorted_out.spawns
        ]
        stats = next((one.spawned for one in rows if one.spawned), {})
        out["spawned"] = {key: value.model_dump() for key, value in stats.items()}
    if sorted_out.spawn_counts:
        out["spawnCounts"] = sorted_out.spawn_counts
    return out


def _leaf(box: str, row: EventBoxOutcome, slot: int | None) -> _Leaf:
    tests = [test for test in row.account_tests if test.slot == slot]
    if len(tests) != len(row.states):
        raise BoxRefused(f"{box} leaf {row.index}: a condition other than the counter: {row.states}")
    if row.item_computed is not None or row.quantity_computed is not None:
        raise BoxRefused(f"{box} leaf {row.index}: the code computes its item or quantity")
    spans = counts.EVERY
    for test in tests:
        spans = counts.intersect(spans, counts.of_test(test))
    place = repr(([(r.start, r.stop) for r in row.ranges], sorted(row.picks)))
    what = row.item or f"{row.family}:{row.family_low}-{row.family_high}-{row.family_except}"
    return _Leaf(row, spans, place, what)


def _milestones(
    box: str, leaves: list[_Leaf], slot: int | None
) -> tuple[list[_Leaf], list[Span]]:
    """The milestone leaves, one per band, and the ordinary counts they leave."""
    places = {leaf.place for leaf in leaves}
    found: dict[tuple[str, str], _Leaf] = {}
    for leaf in leaves:
        if not leaf.spans:
            continue
        sets = any(one.slot == slot for one in leaf.outcome.account_settings)
        bounded = all(high is not None for _low, high in leaf.spans)
        everywhere = bounded and all(
            any(other.what == leaf.what and other.spans == leaf.spans for other in leaves if other.place == place)
            for place in places
        )
        # A leaf that sets the counter is a milestone only where it replaces the
        # roll at every draw range; in one range it is a row for its counts.
        at_every = all(any(other.what == leaf.what for other in leaves if other.place == place) for place in places)
        if (sets and at_every) or everywhere:
            found.setdefault((leaf.what, repr(leaf.spans)), leaf)
    ordinary = counts.EVERY
    for leaf in found.values():
        ordinary = counts.subtract(ordinary, leaf.spans)
        for one in leaf.outcome.account_settings:
            if one.slot == slot:
                # The counts from the band's end to the setting are skipped.
                end = leaf.spans[-1][1]
                assert end is not None
                ordinary = counts.subtract(ordinary, [(end, int(one.value) + 1)])
    if found and not ordinary:
        raise BoxRefused(f"{box}: its milestones cover every count")
    return list(found.values()), ordinary


def _grouped(leaves: list[_Leaf], milestones: list[_Leaf]) -> list[list[_Leaf]]:
    """The ordinary leaves by draw range and item, in the order the code holds them."""
    skip = {(one.what, repr(one.spans)) for one in milestones}
    groups: dict[tuple[str, str], list[_Leaf]] = {}
    for leaf in leaves:
        if (leaf.what, repr(leaf.spans)) in skip or not leaf.spans:
            continue
        groups.setdefault((leaf.place, leaf.what), []).append(leaf)
    return list(groups.values())


def _row(names: Source, box: str, group: list[_Leaf], ordinary: list[Span]) -> dict[str, Any] | None:
    """One row: the item, its chance, and its quantity by count where that differs."""
    bands: list[tuple[list[Span], dict[str, Any]]] = []
    for leaf in group:
        spans = counts.intersect(leaf.spans, ordinary)
        if spans:
            bands.append((spans, _quantity(leaf.outcome)))
    if not bands:
        return None
    first = group[0].outcome
    chances = {round(float(leaf.outcome.chance or 0), 12) for leaf in group}
    if len(chances) != 1:
        raise BoxRefused(f"{box} leaf {first.index}: one draw range with two chances")
    covered: list[Span] = []
    for spans, _amount in bands:
        covered = counts.union(covered, spans)
    same = all(amount == bands[0][1] for _spans, amount in bands)
    row: dict[str, Any] = {
        "items": _items(names, first),
        "chance": float(first.chance) if first.chance is not None else None,
        **bands[0][1],
    }
    if not same or covered != ordinary:
        row["byCount"] = [
            {"counts": _described(spans, ordinary), **amount} for spans, amount in _merged(bands)
        ]
    return row


def _quantity(outcome: EventBoxOutcome) -> dict[str, Any]:
    if outcome.quantity_low is not None:
        return {"low": _number(outcome.quantity_low), "high": _number(outcome.quantity_high)}
    return {"quantity": _number(outcome.quantity) if outcome.quantity is not None else 1}


def _merged(bands: list[tuple[list[Span], dict[str, Any]]]) -> list[tuple[list[Span], dict[str, Any]]]:
    """Bands with the same quantity joined, in count order."""
    out: list[tuple[list[Span], dict[str, Any]]] = []
    for spans, amount in bands:
        for at, (held, same) in enumerate(out):
            if same == amount:
                out[at] = (counts.union(held, spans), same)
                break
        else:
            out.append((spans, amount))
    return sorted(out, key=lambda band: band[0][0][0])


def _described(spans: list[Span], ordinary: list[Span]) -> list[dict[str, Any]]:
    """Each span as ``from``/``to`` counts, ``to`` None for no end.

    A span in the ordinary counts past a skipped stretch carries ``after``: the
    last count before the skip, which is the milestone box (after the 400th).
    """
    out: list[dict[str, Any]] = []
    for low, high in spans:
        entry: dict[str, Any] = {"from": low, "to": None if high is None else high - 1}
        for (_a, end), (start, _b) in zip(ordinary, ordinary[1:], strict=False):
            if end is not None and low == start:
                entry = {"after": end, "to": None if high is None else high - 1}
        out.append(entry)
    return out


def _milestone(names: Source, leaf: _Leaf, slot: int | None) -> dict[str, Any]:
    low, high = leaf.spans[0][0], leaf.spans[-1][1]
    once = any(
        one.slot == slot and high is not None and one.value >= high
        for one in leaf.outcome.account_settings
    )
    return {
        "items": _items(names, leaf.outcome),
        **_quantity(leaf.outcome),
        "from": low,
        "to": None if high is None else high - 1,
        "once": once,
    }


def _items(names: Source, outcome: EventBoxOutcome) -> list[dict[str, Any]]:
    """The item, or every member of the family it picks one of."""
    if outcome.item is not None:
        return [_named(names, outcome.item, outcome)]
    if outcome.family is not None and outcome.family_low is not None and outcome.family_high is not None:
        members = [
            f"{outcome.family}{number}"
            for number in range(int(outcome.family_low), int(outcome.family_high) + 1)
        ]
        return [_named(names, one, outcome) for one in members if one not in outcome.family_except]
    raise BoxRefused(f"{outcome.box} leaf {outcome.index}: no item")


def _named(names: Source, item: str, outcome: EventBoxOutcome) -> dict[str, Any]:
    """An item as a page names it. **An internal id is never a name on the wiki.**

    An id no item carries -- a build's misspelling -- is drawn as the item a
    ``[[correction]]`` in `event_editions.toml` names, with its note; without
    one the box is refused.

    Raises:
        BoxRefused: An id that names no item and has no correction.
    """
    name = names.item_name(item)
    if name not in ("", item):
        return {"id": item, "name": name}
    fixed = corrections().get(item)
    if fixed is None:
        raise BoxRefused(f"{outcome.box} leaf {outcome.index}: {item} names no item and has no correction")
    return {"id": fixed["item"], "name": names.item_name(fixed["item"]), "note": fixed["note"]}


def corrections() -> dict[str, dict[str, str]]:
    """``{id the game wrote: {"item", "note"}}`` from `event_editions.toml`."""
    return {
        str(one["wrote"]): {"item": str(one["item"]), "note": str(one["note"])}
        for one in load("event_editions").get("correction", [])
    }


def _number(value: object) -> int | float:
    number = float(value)  # type: ignore[arg-type]
    return int(number) if number.is_integer() else number
