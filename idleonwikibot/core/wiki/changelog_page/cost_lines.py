"""A changed row's costs, each drawn whole on both sides in place of the columns it is made of."""

from __future__ import annotations

from collections.abc import Callable, Iterator, Mapping
from dataclasses import dataclass

from idleonwikibot.core.diff.presentation.row_style import RowStyle
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki import costs, template
from idleonwikibot.core.wiki.changelog_page.cells import Cells
from idleonwikibot.core.wiki.history.shapes import Entry, objects, text
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.cost import PLACE, Cost
from idleonwikibot.overrides.constants import wiki_choice

#: The currencies the wiki's ``Template:Icons`` draws by their own name.
PICTURED = wiki_choice(("Jade Coin", "Orblet", "Zenith Cluster"), why="a currency is drawn with its picture, as its own page draws it")

#: A field of the row as either side holds it.
type Values = Mapping[str, Json]


@dataclass(frozen=True)
class _Holder:
    """A model with costs that a row is, or holds: the heading its fields are drawn under, and both sides' values."""

    model: type[Model]
    style: RowStyle
    heading: str
    old: Values
    new: Values


def _values(style: RowStyle, model: type[Model], held: Json) -> Values:
    """A side's values by the model's own field names."""
    if not isinstance(held, dict):
        return {}
    by_label = dict(zip(style.order, model.model_fields, strict=False))
    return {name: held[key] for key, name in by_label.items() if key in held}


def _holders(style: RowStyle, old: Json, new: Json, heading: str = "") -> Iterator[_Holder]:
    if style.model is not None and style.model.meta_options.costs:
        yield _Holder(style.model, style, heading, _values(style, style.model, old), _values(style, style.model, new))
    for key, below in style.nested.items():
        was = old.get(key) if isinstance(old, dict) else None
        now = new.get(key) if isinstance(new, dict) else None
        if isinstance(was, dict) or isinstance(now, dict):
            yield from _holders(below, was, now, heading if key in style.lifted else style.labels.get(key, key))


def _item(cost: Cost, values: Values) -> str:
    """The id of the item paid, or ``""`` where it is a currency."""
    held = values.get(cost.paid_in) if cost.paid_in else None
    item = held.get("item") if isinstance(held, dict) else held
    if cost.item:
        return cost.item.format(item) if isinstance(item, int) else ""
    return item if isinstance(item, str) else ""


def paid_items(style: RowStyle, row: Json) -> set[str]:
    """The ids of the items a row's own costs are paid in."""
    if style.model is None:
        return set()
    values = _values(style, style.model, row)
    return {item for cost in style.model.meta_options.costs if (item := _item(cost, values))}


def _paid(cost: Cost, values: Values, cells: Cells) -> str:
    """What is paid, as the page draws it: the item with its picture, or the currency's name."""
    item = _item(cost, values)
    if item:
        return template.inline("ItemDisplay", cells.item_name(item))
    if cost.currency.startswith("{"):
        named = text(dict(values), cost.currency.strip("{}")).strip()
        return named.capitalize() if named.islower() else named
    return f"{template.inline('Icons', cost.currency, '24px')} {cost.currency}" if cost.currency in PICTURED else cost.currency


def _line(cost: Cost, one: _Holder, cells: Cells) -> Entry | None:
    out: Entry = {"label": cost.label}
    at: Values = {PLACE: cells.place} if cost.placed else {}
    for side, values, build in zip(("before", "after"), (one.old, one.new), cells.builds, strict=True):
        if values and (said := costs.drawn(one.model, cost, {**values, **at}, build, _paid(cost, values, cells))):
            out[side] = said
    # What is beneath the formula follows from it and from the last level, which has a line of its own.
    formulas = [text(out, side).partition("<br>")[0] for side in ("before", "after")]
    return None if len(out) == 1 or (cells.changed and formulas[0] == formulas[1]) else out


def _placed(fields: list[Entry], one: _Holder, cells: Cells, renamed: Callable[[str], str]) -> list[Entry]:
    """The holder's fields with each cost's columns drawn as the cost, where the first of them stood."""
    names = dict(zip(one.model.model_fields, one.style.order, strict=False))
    lines = [(cost, line) for cost in one.model.meta_options.costs if (line := _line(cost, one, cells)) is not None]
    covered = {renamed(one.style.labels[names[part]]) for cost, _ in lines for part in cost.columns}
    if not lines:
        return fields
    at = next((i for i, field in enumerate(fields) if text(field, "label") in covered), len(fields))
    kept = [field for field in fields if text(field, "label") not in covered]
    at -= sum(text(field, "label") in covered for field in fields[:at])
    return [*kept[:at], *(line for _, line in lines), *kept[at:]]


def with_costs(fields: list[Entry], style: RowStyle, old: Json, new: Json, cells: Cells, rename: Mapping[str, str]) -> list[Entry]:
    """A row's drawn fields with every cost its model, or a model it holds, declares drawn whole.

    A cost whose columns changed is one line: what is paid, its formula and its total, before and after.
    """
    for one in _holders(style, old, new):
        def renamed(label: str) -> str:
            return rename.get(label, label)

        if not one.heading:
            fields = _placed(fields, one, cells, renamed)
            continue
        fields = [{**field, "inside": list(_placed(objects(field["inside"]), one, cells, renamed))}
                  if text(field, "label") == one.heading and "inside" in field else field for field in fields]
    return fields
