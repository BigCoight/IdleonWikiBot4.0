"""An event box's leaves folded into its loot table, for an ordinary box.

`EventBoxFacts` gives one row per leaf of the box's branch: an outcome and every
condition on the way to it. A reader wants one row per draw range, so the
leaves are folded:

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

What a box states beside its table -- where it cannot be opened, a replacing
prize, a once-per-account bonus, an override roll, spawns -- is sorted out first
(:mod:`.event_box_rules`).

**Refused rather than guessed:** a leaf behind a condition other than the
counter (a map, a second slot), a quantity or item the code computes, a counter
raised after the roll, and rolls that are not independent. The table says why,
naming the box and the leaf.
"""

from __future__ import annotations

from dataclasses import dataclass

from idleonwikibot.models.misc.event_box_outcome import EventBoxOutcome
from idleonwikibot.models.misc.event_box_table import (
    BoxAmount,
    BoxCountBand,
    BoxCounts,
    BoxMilestone,
    BoxOnce,
    BoxOverride,
    BoxRareRule,
    BoxRow,
    BoxSpawn,
    BoxSpawnCount,
    EventBoxTable,
)
from idleonwikibot.repos.misc import event_box_counts as counts
from idleonwikibot.repos.misc.event_box_counts import Span
from idleonwikibot.repos.misc.event_box_rules import IsMonster, classify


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


def fold(box: str, rows: list[EventBoxOutcome], is_monster: IsMonster) -> EventBoxTable:
    """``box``'s loot table from its leaves, or the reason it is refused.

    Args:
        box: The box's item id.
        rows: Its leaves, from one build.
        is_monster: Whether an id is a monster in that build.
    """
    try:
        return _fold(box, rows, is_monster)
    except BoxRefused as error:
        return EventBoxTable(box=box, refused=str(error))


def _fold(box: str, rows: list[EventBoxOutcome], is_monster: IsMonster) -> EventBoxTable:
    if not rows:
        raise BoxRefused(f"{box}: no outcome")
    counter = rows[0].counter
    if counter is not None and not counter.before_roll:
        raise BoxRefused(f"{box}: its counter is raised after the roll")
    slot = counter.slot if counter is not None else None
    sorted_out = classify(rows, is_monster)
    if sorted_out.tangled is not None:
        raise BoxRefused(f"{box}: {sorted_out.tangled}")
    leaves = [_leaf(box, row, slot) for row in sorted_out.rows]
    milestones, ordinary = _milestones(box, leaves, slot) if leaves else ([], counts.EVERY)
    table = [_row(box, group, ordinary) for group in _grouped(leaves, milestones)]
    stats = next((one.spawned for one in rows if one.spawned), {})
    return EventBoxTable(
        box=box,
        milestones=[_milestone(one, slot) for one in milestones],
        rows=[row for row in table if row is not None],
        opening=sorted_out.opening,
        rare=BoxRareRule.model_validate(sorted_out.rare) if sorted_out.rare is not None else None,
        once=[BoxOnce(items=_items(one), amount=_amount(one)) for one in sorted_out.once],
        once_while_event=bool(sorted_out.once) and sorted_out.once_while_event,
        override=BoxOverride(
            item=str(sorted_out.override["item"]), one_in=sorted_out.override["one_in"]
        )
        if sorted_out.override is not None
        else None,
        spawns=[
            BoxSpawn(monster=str(one.monster or one.item), chance=float(one.chance or 0))
            for one in sorted_out.spawns
        ],
        spawned=dict(stats) if sorted_out.spawns else {},
        spawn_counts=[BoxSpawnCount.model_validate(one) for one in sorted_out.spawn_counts],
    )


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


def _row(box: str, group: list[_Leaf], ordinary: list[Span]) -> BoxRow | None:
    """One row: the item, its chance, and its quantity by count where that differs."""
    bands: list[tuple[list[Span], BoxAmount]] = []
    for leaf in group:
        spans = counts.intersect(leaf.spans, ordinary)
        if spans:
            bands.append((spans, _amount(leaf.outcome)))
    if not bands:
        return None
    first = group[0].outcome
    chances = {round(float(leaf.outcome.chance or 0), 12) for leaf in group}
    if len(chances) != 1:
        raise BoxRefused(f"{box} leaf {first.index}: one draw range with two chances")
    covered: list[Span] = []
    for spans, _amount_of in bands:
        covered = counts.union(covered, spans)
    same = all(amount == bands[0][1] for _spans, amount in bands)
    by_count: list[BoxCountBand] = []
    if not same or covered != ordinary:
        by_count = [
            BoxCountBand(counts=_described(spans, ordinary), amount=amount)
            for spans, amount in _merged(bands)
        ]
    return BoxRow(
        items=_items(first),
        chance=float(first.chance) if first.chance is not None else None,
        amount=bands[0][1],
        by_count=by_count,
    )


def _amount(outcome: EventBoxOutcome) -> BoxAmount:
    if outcome.quantity_low is not None:
        return BoxAmount(low=_number(outcome.quantity_low), high=_number(outcome.quantity_high))
    return BoxAmount(quantity=_number(outcome.quantity) if outcome.quantity is not None else 1)


def _merged(bands: list[tuple[list[Span], BoxAmount]]) -> list[tuple[list[Span], BoxAmount]]:
    """Bands with the same quantity joined, in count order."""
    out: list[tuple[list[Span], BoxAmount]] = []
    for spans, amount in bands:
        for at, (held, same) in enumerate(out):
            if same == amount:
                out[at] = (counts.union(held, spans), same)
                break
        else:
            out.append((spans, amount))
    return sorted(out, key=lambda band: band[0][0][0])


def _described(spans: list[Span], ordinary: list[Span]) -> list[BoxCounts]:
    """Each span as ``start``/``to`` counts, ``to`` None for no end.

    A span in the ordinary counts past a skipped stretch carries ``after``: the
    last count before the skip, which is the milestone box (after the 400th).
    """
    out: list[BoxCounts] = []
    for low, high in spans:
        entry = BoxCounts(start=low, to=None if high is None else high - 1)
        for (_a, end), (start, _b) in zip(ordinary, ordinary[1:], strict=False):
            if end is not None and low == start:
                entry = BoxCounts(after=end, to=None if high is None else high - 1)
        out.append(entry)
    return out


def _milestone(leaf: _Leaf, slot: int | None) -> BoxMilestone:
    low, high = leaf.spans[0][0], leaf.spans[-1][1]
    once = any(
        one.slot == slot and high is not None and one.value >= high
        for one in leaf.outcome.account_settings
    )
    return BoxMilestone(
        items=_items(leaf.outcome),
        amount=_amount(leaf.outcome),
        start=low,
        to=None if high is None else high - 1,
        once=once,
    )


def _items(outcome: EventBoxOutcome) -> list[str]:
    """The item, or every member of the family it picks one of."""
    if outcome.item is not None:
        return [outcome.item]
    if outcome.family is not None and outcome.family_low is not None and outcome.family_high is not None:
        members = [
            f"{outcome.family}{number}"
            for number in range(int(outcome.family_low), int(outcome.family_high) + 1)
        ]
        return [one for one in members if one not in outcome.family_except]
    raise BoxRefused(f"{outcome.box} leaf {outcome.index}: no item")


def _number(value: object) -> int | float:
    number = float(value)  # type: ignore[arg-type]
    return int(number) if number.is_integer() else number
