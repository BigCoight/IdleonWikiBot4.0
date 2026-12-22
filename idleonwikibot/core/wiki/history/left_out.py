"""What a changed row says that a History leaves out: a second wording of a change, and what only code reads."""

from __future__ import annotations

import json
import re

from idleonwikibot.core.wiki.history.shapes import SIDES, Entry, objects, text

#: A curve's value at a few levels, said once a row.
AT_LEVEL = "At level"
#: Labels saying a curve the row draws already, when one of :data:`CURVES` is beside them.
SECOND_WORDINGS = frozenset({"Bonus per level", "Per level", "Dollar curve"})
#: What a recipe says that is worked out from its components' own recipes: every component opened into raw
#: materials, and what those sell for. It moves when another item's recipe does, which that item's rows say.
WORKED_OUT = frozenset({"Detailed recipe", "Sell price"})
#: The field of an item holding its recipe, and the repository whose rows are recipes.
RECIPE, RECIPES = "Recipe", "AnvilRecipeRepo"
#: A field drawing a row's curve.
CURVES = ("curve", "Scaling")
#: A field holding what the code reads.
READ = re.compile(r"(^|\s)reads?$", re.IGNORECASE)


def _raw(value: str) -> bool:
    """Whether a value is an object printed as JSON, which says nothing to a reader."""
    if not value.startswith(('{"', "[{")):
        return False
    try:
        json.loads(value)
    except ValueError:
        return False
    return True


#: A row's place in its table, where the build gave it no name.
PLACE = re.compile(r"\d+(:\d+)*")
#: The game's own name for a drop table several monsters roll.
SHARED_TABLE = re.compile(r"^DropTable\d+")


def _in_words(field: Entry, within: str) -> Entry:
    """A field without a bare place for its label or the game's name for a shared drop table."""
    label = text(field, "label")
    out: Entry = {**field, "label": f"{within} {label}"} if within and label.isdigit() else dict(field)
    for side in ("before", "after"):
        if side in out:
            out[side] = SHARED_TABLE.sub("Shared drop table", text(out, side))
    return out


def kept_fields(fields: list[Entry], within: str = "", recipe: bool = False) -> list[Entry]:
    """The fields a History draws, at every depth; ``within`` is the list they are entries of.

    Args:
        recipe: Whether the fields are a recipe's.
    """
    labels = [text(one, "label") for one in fields]
    curved = any(label.endswith(CURVES) and label not in SECOND_WORDINGS for label in labels)
    out: list[Entry] = []
    levelled = False
    for one, label in zip(fields, labels, strict=True):
        if (recipe and label in WORKED_OUT) or READ.search(label) or (curved and label in SECOND_WORDINGS) or any(_raw(text(one, side)) for side in ("before", "after")):
            continue
        if label.startswith(AT_LEVEL):
            if levelled:
                continue
            levelled = True
        if "inside" in one:
            inside = kept_fields(objects(one["inside"]), label, recipe=label == RECIPE)
            if not inside:
                continue
            held: Entry = {**one}
            held["inside"] = list(inside)
            one = held
        out.append(_in_words(one, within))
    return out


def kept_table(table: Entry) -> Entry | None:
    """A table with each row's drawn fields, or ``None`` where no row is left; rows drawn alike are one."""
    out: Entry = {name: value for name, value in table.items() if name not in SIDES}
    for side in SIDES:
        rows: list[Entry] = []
        said: set[str] = set()
        for row in objects(table.get(side)):
            fields = kept_fields(objects(row.get("fields")), recipe=text(table, "repository") == RECIPES)
            name = text(row, "name")
            if PLACE.fullmatch(name):
                name = f"{text(table, 'name')} {name}"
            drawn: Entry = {"name": name, "fields": list(fields)}
            alike = json.dumps(drawn, sort_keys=True)
            if alike in said or (side == "changed" and not fields):
                continue
            said.add(alike)
            rows.append({**row, **drawn})
        if rows:
            out[side] = list(rows)
    return out if any(side in out for side in SIDES) else None
