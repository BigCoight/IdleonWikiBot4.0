"""A place another thing now fills: drawn as the thing that came and the thing that left.

A table keyed by place (a Gem Shop slot) holds another thing once the game puts a new item in it, which is no
change of the old one. ``changelog_systems.toml`` ``[readable.<Repo>] filled_by`` names the field saying what
fills the place.
"""

from __future__ import annotations

from idleonwikibot.core.extract.game_values import Json

type Drawn = dict[str, Json]


def _side(fields: Json, kept: str, name: str) -> list[Json]:
    """The fields with one side kept, without those the other side alone has and the one saying the row's name."""
    other = "after" if kept == "before" else "before"
    out: list[Json] = []
    for one in fields if isinstance(fields, list) else ():
        if not isinstance(one, dict) or one.get(kept) == name:
            continue
        field = {key: value for key, value in one.items() if key != other}
        if "inside" in field:
            field["inside"] = _side(field["inside"], kept, name)
        if kept in field or field.get("inside"):
            out.append(field)
    return out


def refilled(row: Drawn, was: Drawn) -> tuple[Drawn, Drawn]:
    """The row of what came and the row of what left; ``was`` is the heading the place had (its name and picture)."""
    came: Drawn = {**row, "fields": _side(row.get("fields"), "after", str(row["name"]))}
    left: Drawn = {**was, "key": row["key"], "fields": _side(row.get("fields"), "before", str(was["name"]))}
    return came, left
