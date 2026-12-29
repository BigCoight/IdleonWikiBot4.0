"""One changed row of a system as the changelog draws it, named and marked."""

from __future__ import annotations

import json
import re
from collections.abc import Mapping

from idleonwikibot.core.diff.changelog.pages import Page, RowLine
from idleonwikibot.core.diff.data import RepoDiff, missing
from idleonwikibot.core.diff.presentation.model_style import style_for
from idleonwikibot.core.diff.subjects import UNRESOLVED, Names
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki import changes, template
from idleonwikibot.core.wiki.changelog_page.cells import _ID, Cells, _fields, newest_names
from idleonwikibot.core.wiki.changelog_page.cost_lines import paid_items, with_costs
from idleonwikibot.core.wiki.changelog_page.curve_levels import level_line
from idleonwikibot.core.wiki.changelog_page.fills import curve_of, filled, marked
from idleonwikibot.core.wiki.changelog_page.marking import gameplay, marking
from idleonwikibot.core.wiki.changelog_page.nested_fields import tidied
from idleonwikibot.core.wiki.changelog_page.renames import renames_once
from idleonwikibot.core.wiki.changelog_page.slots import refilled
from idleonwikibot.core.wiki.history.shapes import SIDES, Entry, objects, text
from idleonwikibot.core.wiki.part import with_breaks
from idleonwikibot.core.wiki.subject_drawings import heading_kind, is_drawn
from idleonwikibot.models._core.types import spaced
from idleonwikibot.overrides.constants import wiki_choice
from idleonwikibot.views.picture_index import PictureIndex


def units_of(area: Mapping[str, Json]) -> list[tuple[str, int]]:
    """An area's parts when drawn a page each, as ``Module:Changelog``'s ``units_of``:
    its systems, or a system named as its area's tables and subsystems; with each
    one's longest row list, which decides how many parts it would take."""

    def longest(node: Entry) -> int:
        here = max(len(held) if isinstance(held := node.get(side), list) else 0 for side in SIDES)
        return max([here, *(longest(one) for key in ("tables", "subsystems") for one in objects(node.get(key)))])

    out: list[tuple[str, int]] = []
    for system in objects(area.get("systems")):
        if system.get("name") == area.get("name"):
            for kid in [*objects(system.get("tables")), *objects(system.get("subsystems"))]:
                out.append((text(kid, "name"), longest(kid)))
        else:
            out.append((text(system, "name"), longest(system)))
    return out


def _old_row(repo: RepoDiff, key: str) -> Json:
    """The row as the older build had it: the whole row with each changed field put back."""
    row = repo.rows.get(key)
    change = next((one for one in repo.changed if one.key == key), None)
    if row is None or change is None:
        return row
    old: dict[str, Json] = dict(row)
    for one in change.fields:
        if "." in one.field or "[" in one.field:
            continue
        old.pop(one.field, None)
        if not missing(one.before):
            old[one.field] = one.before
    return old


def _marked_by(rule: Mapping[str, Json], name: str, row: Json, key: str) -> str:
    """A text with its ``{`` filled by its system's ``fill`` rule, where it has one."""
    form = rule.get("fill")
    if not form or "{" not in name or not isinstance(row, dict):
        return name
    said = _formatted(str(form), row, key)
    return name.replace("{", said) if said else name


def _marked(row: Json) -> bool:
    """Whether a whole row holds a game text with a mark to fill."""
    return isinstance(row, dict) and any(isinstance(v, str) and marked(v) for v in row.values())


#: The fields a row's own name is read from where the game ships no display name.
NAME_FIELDS = ("name", "displayName")


def _named(rule: object, row: Json, key: str, export: Mapping[str, Json]) -> str:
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
        at = str(row.get(rule["key"]))
        joined = rows.get(at) if isinstance(rows, dict) else None
        if not isinstance(joined, dict):
            if "{row[" not in rule["format"]:
                return ""  # the thing's own id, which the heading reads by the build's names
            joined = {"displayName": newest_names(rule["from"]).get(at, "")}
        return _formatted(str(rule["format"]), {**joined, "row": row}, key)
    return _formatted(str(rule), row, key)


#: The place a key ends in, counted from 0.
_PLACE = re.compile(r"\d+$")


def _formatted(form: str, row: Mapping[str, Json], key: str) -> str:
    """``form`` filled from the row, or ``""`` where a field it names is missing or empty."""
    filled = {name: value for name, value in row.items() if value not in (None, "")}
    try:
        return form.format_map({**filled, "_key": key, **({"_count": int(found[0]) + 1} if (found := _PLACE.search(key)) else {})})
    except (KeyError, IndexError, ValueError):
        return ""


def _own_name(row: RowLine, whole: Json) -> str:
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

#: A row heading that is only a number: the game gives the row no name.
_BARE = re.compile(r"-?\d+(?:[:._-]\d+)*")

#: A row the game holds a place with: named for a filler, ``Error``, or nothing.
_HELD_PLACE = re.compile(r"(?i).*filler.*|\s*|error")


#: Where a text's first sentence ends.
_SENTENCE_END = re.compile(r"[.!?](?:\s|_|$)")


def _undefined(row: Json) -> bool:
    """Whether a row's model says the build does not define its thing yet: kept in
    the export, left off the page."""
    return isinstance(row, dict) and row.get("defined") is False

def _row(row: RowLine, page: Page, repo: RepoDiff, cells: Cells) -> dict[str, Json] | None:
    rule = marking().readable.get(page.slug, {})
    new = repo.rows.get(row.key)
    old = _old_row(repo, row.key) if row.kind == "changed" else new
    if row.kind == "removed":
        old, new = new, None
    whole: Json = new if new is not None else old
    if _undefined(whole):
        return None
    cells.changed = row.kind == "changed"
    cells.place = repo.order.index(row.key) if row.kind != "removed" and row.key in repo.order else None
    heading = _heading(row, page, rule, whole, cells)
    name = heading["name"]
    if _BARE.fullmatch(name) or _HELD_PLACE.fullmatch(name):
        return None
    cells.curve_shown = _marked(whole) and curve_of(whole) is not None
    fields: list[dict[str, Json]] = []
    for where, lines in row.groups:
        if where and marking().hides(page.slug, where):
            continue
        inside = _fields(list(lines), cells, rule, old, new)
        if where and inside:
            fields.append({"label": where, "inside": list(inside)})
        else:
            fields += inside
    # A field saying only the row's own name repeats its heading.
    fields = [one for one in fields if not (one.get("after") == name and one.get("before", name) == name)]
    renames = rule.get("rename")
    called = {str(was): str(now) for was, now in renames.items()} if isinstance(renames, dict) else {}
    before = None if row.kind == "added" else old
    fields = with_costs(fields, style_for(page.slug), before, new, cells, called)
    fields = tidied(fields, style_for(page.slug), before, new, called)
    if row.kind == "changed" and not fields:
        return None
    if cells.changed and (levels := level_line(old, new)) is not None:
        fields.append(levels)
    return {**heading, "key": row.key, "fields": list(fields)}


def _heading(row: RowLine, page: Page, rule: Mapping[str, Json], whole: Json, cells: Cells) -> dict[str, str]:
    """A row's name as the page draws it, and its picture where it has one that is not of what it costs."""
    name = (
        _named(rule.get("name"), whole, row.key, cells.export)
        or _own_name(row, whole)
        or changes._display(row, heading_kind(style_for(page.slug)))
    )
    if rule.get("first_sentence"):
        name = _SENTENCE_END.split(name, maxsplit=1)[0]
    if not is_drawn(name):
        name = spaced(name)
        name = with_breaks(filled(_marked_by(rule, name, whole, row.key), whole)).replace("<br>", " ")
        if _ID.match(name) and (item := cells.names.item_name(name)) != name:
            name = template.inline("ItemDisplay", item)
    name = own_page(name, cells.repository, row.key, cells.pictures)
    drawn = cells.picture(row.key, whole, name)
    if drawn.item:
        return {"name": template.inline("ItemDisplay", drawn.item)}
    if not drawn.file or drawn.file in {f"{cells.item_name(one)}.png" for one in paid_items(style_for(page.slug), whole)}:
        return {"name": name}
    return {"name": name, "picture": drawn.file}


def own_page(name: str, repository: str, key: str, pictures: PictureIndex | None) -> str:
    """``name``, or the row's own item where the name it went by on that build is now another item's.

    Two items the game once named alike are told apart by the newest build's names, so an older
    row never links the other item's page.
    """
    if pictures is None or not (said := _ITEM.fullmatch(name)):
        return name
    now = pictures.of(repository, key).item
    return template.inline("ItemDisplay", now) if now and now != said[1] and said[1] in pictures.items else name


def _refills(rows: dict[str, list[dict[str, Json]]], page: Page, repo: RepoDiff, cells: Cells) -> None:
    """Moves each changed row whose place another thing now fills to the new and the removed rows."""
    rule = marking().readable.get(page.slug, {})
    moved = {one.key for one in repo.changed if any(line.field == rule.get("filled_by") for line in one.fields)}
    lines = {one.key: one for one in page.rows if one.key in moved}
    for row in [one for one in rows["changed"] if text(one, "key") in moved]:
        rows["changed"].remove(row)
        key = text(row, "key")
        came, left = refilled(row, dict(_heading(lines[key], page, rule, _old_row(repo, key), cells)))
        rows["new"].append(came)
        rows["removed"].append(left)


#: A table a build brings whole that draws more items than this links them by name: an item's hover card is
#: some 4 KB of a page's 2 MB. `Module:History`'s ``HOVER_CARDS`` is the same limit.
HOVER_CARDS = wiki_choice(200, why="Module:History draws a history naming more items than this without their cards")

#: A row's name that is one item's drawing.
_ITEM = re.compile(re.escape(template.inline("ItemDisplay", "\0")).replace("\0", r"([^|{}]+)"))


def cards_kept(table: Mapping[str, Json]) -> dict[str, Json]:
    """A table a build brings, its items as links by name where it draws more than :data:`HOVER_CARDS`."""
    rows = objects(table.get("new"))
    if sum(_ITEM.fullmatch(text(one, "name")) is not None for one in rows) <= HOVER_CARDS:
        return dict(table)
    return {**table, "new": [{**one, "name": _ITEM.sub(r"[[\1]]", text(one, "name"))} for one in rows]}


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
    export: Mapping[str, Json] | None = None,
    pictures: PictureIndex | None = None,
    names: Names = UNRESOLVED,
    builds: tuple[str, str] = ("", ""),
) -> dict[str, Json] | None:
    """One repository's changes as the data page holds them, or ``None`` with none to show.

    Args:
        export: The newer build's data artefact, for a ``name`` rule naming another
            repository's row and for a row's place.
        builds: The older and the newer build's labels, for a cost's own rule.
        pictures: The build's picture index, for each row's picture; ``None`` draws none.
    """
    cells = Cells(page.slug, export=export or {}, pictures=pictures, names=names, builds=builds)
    out: dict[str, Json] = {"name": page.title}
    drawn = {key: [row for one in page.rows if one.kind == kind and (row := _row(one, page, repo, cells))]
             for kind, key in (("changed", "changed"), ("added", "new"), ("removed", "removed"))}
    _refills(drawn, page, repo, cells)
    drawn["changed"] = renames_once(drawn["changed"])
    out |= {key: list(once) for key, rows in drawn.items() if (once := said_once(rows))}
    undecided |= cells.undecided
    if not any(key in out for key in ("changed", "new", "removed")):
        return None
    return out
