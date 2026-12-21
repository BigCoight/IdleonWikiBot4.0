"""One changed row of a system as the changelog draws it, named and marked."""

from __future__ import annotations

import json
import re
from collections.abc import Mapping
from typing import Any

from idleonwikibot.core.diff.changelog.pages import Page, RowLine
from idleonwikibot.core.diff.data import RepoDiff
from idleonwikibot.core.diff.presentation.model_style import style_for
from idleonwikibot.core.diff.subjects import UNRESOLVED, Names
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki import changes
from idleonwikibot.core.wiki.changelog_page.cells import Cells, _curve, _fields, filled
from idleonwikibot.core.wiki.changelog_page.marking import gameplay, marking
from idleonwikibot.core.wiki.part import with_breaks
from idleonwikibot.core.wiki.subject_drawings import heading_kind, is_drawn
from idleonwikibot.views.picture_index import PictureIndex


def units_of(area: Mapping[str, Any]) -> list[tuple[str, int]]:
    """An area's parts when drawn a page each, as ``Module:Changelog``'s ``units_of``:
    its systems, or a system named as its area's tables and subsystems; with each
    one's longest row list, which decides how many parts it would take."""

    def longest(node: Any) -> int:
        if isinstance(node, dict):
            here = max((len(node.get(side, [])) for side in ("new", "changed", "removed")), default=0)
            return max([here, *(longest(one) for key in ("tables", "subsystems") for one in node.get(key, []))])
        return 0

    out: list[tuple[str, int]] = []
    for system in area.get("systems", []):
        if system.get("name") == area.get("name"):
            for kid in [*system.get("tables", []), *system.get("subsystems", [])]:
                out.append((str(kid.get("name")), longest(kid)))
        else:
            out.append((str(system.get("name")), longest(system)))
    return out


def _old_row(repo: RepoDiff, key: str) -> Any:
    """The row as the older build had it: the whole row with each changed field put back."""
    row = repo.rows.get(key)
    change = next((one for one in repo.changed if one.key == key), None)
    if row is None or change is None:
        return row
    old: dict[str, object] = dict(row)
    for one in change.fields:
        if "." not in one.field and "[" not in one.field:
            old[one.field] = one.before
    return old


def _marked_by(rule: Mapping[str, Any], text: str, row: Any, key: str) -> str:
    """A text with its ``{`` filled by its system's ``fill`` rule, where it has one."""
    form = rule.get("fill")
    if not form or "{" not in text or not isinstance(row, dict):
        return text
    said = _formatted(str(form), row, key)
    return text.replace("{", said) if said else text


def _marked(row: Any) -> bool:
    """Whether a whole row holds a game text with a mark to fill."""
    return isinstance(row, dict) and any(isinstance(v, str) and ("{" in v or "}" in v) for v in row.values())


#: The fields a row's own name is read from where the game ships no display name.
NAME_FIELDS = ("name", "displayName")


def _named(rule: Any, row: Any, key: str, export: Mapping[str, Any]) -> str:
    """A row's name from its system's ``name`` rule, or ``""`` where the rule gives none.

    A list of rules is tried in order, so a row the first cannot name (an order
    pointing at an upgrade the game does not hold yet) falls to the next.
    """
    if not rule or not isinstance(row, dict):
        return ""
    if isinstance(rule, list):
        return next((said for one in rule if (said := _named(one, row, key, export))), "")
    if isinstance(rule, dict):
        rows = next((v for k, v in export.items() if k.rpartition("/")[2] == rule["from"]), None)
        joined = rows.get(str(row.get(rule["key"]))) if isinstance(rows, dict) else None
        return _formatted(str(rule["format"]), joined, key) if isinstance(joined, dict) else ""
    return _formatted(str(rule), row, key)


def _formatted(form: str, row: Mapping[str, Any], key: str) -> str:
    """``form`` filled from the row, or ``""`` where a field it names is missing or empty."""
    filled = {name: value for name, value in row.items() if value not in (None, "")}
    try:
        return form.format_map({**filled, "_key": key})
    except (KeyError, IndexError, ValueError):
        return ""


def _own_name(row: RowLine, whole: Any) -> str:
    """The row's own name field where its heading is only its key, or ``""``."""
    if row.title not in ("", row.key) or not isinstance(whole, dict):
        return ""
    return next((str(whole[one]) for one in NAME_FIELDS if isinstance(whole.get(one), str) and whole[one]), "")


#: A key that is itself a name: words with a space between (the game's text writes
#: an underscore for one: ``COPPER_SET``), or one capitalised word.
_WORDS = re.compile(r"[A-Za-z].*[ _]|^[A-Z][a-z]+$")


def real_name(repository: str, key: str, row: Json, export: Mapping[str, Json]) -> str:
    """A row's name as a player reads it, or ``""`` where only its internal key is known.

    The system's ``name`` rule, the model's title field, the row's own ``name`` or
    ``displayName``, or a key that is itself words, in that order.
    """
    said = _named(marking().name_rule(repository), row, key, export) or style_for(repository).name_of(row)
    if not said and isinstance(row, dict):
        said = next((value for one in NAME_FIELDS if isinstance(value := row.get(one), str) and value), "")
    if said and said != key:
        return said
    return key if _WORDS.search(key) else ""


def unnamed(export: Mapping[str, Json]) -> list[str]:
    """The published repositories no row of which has a real name on a build.

    Such a table is a lookup, a constant or a calculator's internals, and is
    marked plumbing; or it is a real table and needs a ``name`` rule.

    Args:
        export: A build's exported rows, by ``<folder>/<Repository>``.
    """
    by_name: dict[str, Json] = {path.rpartition("/")[2]: rows for path, rows in export.items()}
    return sorted(
        name for name in gameplay()
        if isinstance(rows := by_name.get(name), dict) and rows
        and not any(real_name(name, key, row, export) for key, row in rows.items())
    )

def _undefined(row: Json) -> bool:
    """Whether a row's model says the build does not define its thing yet: kept in
    the export, left off the page."""
    return isinstance(row, dict) and row.get("defined") is False

def _row(row: RowLine, page: Page, repo: RepoDiff, cells: Cells) -> dict[str, Any] | None:
    rule = marking().readable.get(page.slug, {})
    new = repo.rows.get(row.key)
    old = _old_row(repo, row.key) if row.kind == "changed" else new
    if row.kind == "removed":
        old, new = new, None
    whole: Json = new if new is not None else old
    if _undefined(whole):
        return None
    name = (
        _named(rule.get("name"), whole, row.key, cells.export)
        or _own_name(row, whole)
        or changes._display(row, heading_kind(style_for(page.slug)))
    )
    if not is_drawn(name):
        name = with_breaks(filled(_marked_by(rule, name, whole, row.key), whole)).replace("<br>", " ")
    drawn = cells.picture(row.key, whole, name)
    cells.curve_shown = _marked(whole) and _curve(whole) is not None
    fields: list[dict[str, Any]] = []
    for where, lines in row.groups:
        inside = _fields(list(lines), cells, rule, old, new)
        if where and inside:
            fields.append({"label": where, "inside": inside})
        else:
            fields += inside
    # A field saying only the row's own name repeats its heading.
    fields = [one for one in fields if not (one.get("after") == name and one.get("before", name) == name)]
    if row.kind == "changed" and not fields:
        return None
    if drawn.item:
        return {"name": f"{{{{ItemDisplay|{drawn.item}}}}}", "key": row.key, "fields": fields}
    if drawn.file:
        return {"name": name, "key": row.key, "picture": drawn.file, "fields": fields}
    return {"name": name, "key": row.key, "fields": fields}


def said_once(rows: list[dict[str, Json]]) -> list[dict[str, Json]]:
    """The rows without those a reader sees twice: one drawn as an earlier row is, all but its key.

    The game keeps copies of an item under one name (a nametag and its replica),
    and a patch changes both alike.
    """
    first: dict[str, dict[str, Json]] = {}
    for row in rows:
        first.setdefault(json.dumps({**row, "key": ""}, sort_keys=True), row)
    return list(first.values())


def system(
    page: Page,
    repo: RepoDiff,
    undecided: set[str],
    export: Mapping[str, Any] | None = None,
    pictures: PictureIndex | None = None,
    names: Names = UNRESOLVED,
) -> dict[str, Any] | None:
    """One repository's changes as the data page holds them, or ``None`` with none to show.

    Args:
        export: The newer build's data artefact, for a ``name`` rule naming another
            repository's row and for a row's place.
        pictures: The build's picture index, for each row's picture; ``None`` draws none.
    """
    cells = Cells(page.slug, export=export or {}, pictures=pictures, names=names)
    out: dict[str, Any] = {"name": page.title}
    for kind, key in (("changed", "changed"), ("added", "new"), ("removed", "removed")):
        rows = said_once([drawn for one in page.rows if one.kind == kind and (drawn := _row(one, page, repo, cells))])
        if rows:
            out[key] = rows
    undecided |= cells.undecided
    if not any(key in out for key in ("changed", "new", "removed")):
        return None
    return out
