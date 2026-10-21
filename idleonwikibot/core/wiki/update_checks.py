"""Before and after a data page is sent: who reads it, and whether those pages still render.

**A page is checked before it is sent.** Each reader is rendered with the new
data in place of the live page (TemplateSandbox), and a problem it would show
that it does not show now stops the run before anything is written: a subject
module reading a field the new data no longer publishes says so in red.

**Readers are followed, not listed.** A data page is loaded by a module; a
template calls the module; an article calls the template. Another path goes
through Cargo: a template that queries a table the data page fills reads the
page as well, though nothing transcludes it. Both are followed, so a subject
that gains a reader is purged without anyone remembering to say so.
"""

from __future__ import annotations

import json
import re
import time
from collections.abc import Callable, Collection, Iterable, Mapping, Sequence
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass

from idleonwikibot.core.wiki.client import Wiki, WikiError
from idleonwikibot.core.wiki.data_page import DataPage

#: The namespaces a reader can pass through on its way to an article. Everything
#: else (Help, User, Talk) is a page about the data, not a use of it.
CARRIERS = ("Module", "Template", "Data")

#: What a render must not hold. A Lua error and an `#ifexpr` error both
#: print `class="error"`; the number templates print the other two.
SIGNS = {
    'class="error"': "error",
    "scribunto-error": "Lua error",
    "BAD NUMBER": "<BAD NUMBER>",
    "1 in INF": "1 in INF",
}

#: How many pages of each kind an ordinary run parses. A full scan of every item
#: page is thousands of parses; `--scan-all` asks for it.
SAMPLE = 50

#: How many pages are parsed at once. Every parse only reads, so they overlap; the wiki
#: answers a handful of readers at a time without throttling.
WORKERS = 6

#: How often a parse the wiki's edge refused (a 5xx) is tried, and the seconds waited before the next.
ATTEMPTS, PAUSE = 4, 5.0


def _retried[T](call: Callable[[], T]) -> T:
    """``call()``, tried again where the wiki's edge answered with a server error.

    Raises:
        WikiError: If the last attempt fails, or the wiki refused for any other reason.
    """
    for attempt in range(1, ATTEMPTS + 1):
        try:
            return call()
        except WikiError as error:
            if attempt == ATTEMPTS or "HTTP Error 5" not in str(error):
                raise
            time.sleep(PAUSE * attempt)
    raise AssertionError("unreachable")


def _queries(text: str, table: str) -> bool:
    """Whether a module or template's text queries this Cargo table."""
    return bool(
        re.search(
            rf"(?:tables?\s*=|cargo\.query\()\s*['\"]?[^\n|}}]{{0,120}}?\b{re.escape(table)}\b",
            text,
        )
    )


def _namespace(title: str) -> str:
    return title.split(":", 1)[0] if ":" in title else ""


def readers_of(wiki: Wiki, data_title: str, tables: Collection[str]) -> list[str]:
    """The articles that show a data page's rows, sorted.

    Args:
        wiki: A client; reading only.
        data_title: The ``Module:X/data.json`` page.
        tables: The Cargo tables it fills; a carrier that queries one is
            followed as if it had loaded the data.
    """
    queue = [data_title]
    for table in sorted(tables):
        for title in wiki.search_text(table, "10|828"):
            text = wiki.read(title)
            if text and _queries(text, table):
                queue.append(title)
    seen = set(queue)
    articles: set[str] = set()
    while queue:
        for title in wiki.embedded_in(queue.pop()):
            if title in seen:
                continue
            seen.add(title)
            space = _namespace(title)
            if space in CARRIERS:
                queue.append(title)
            elif space == "":
                articles.add(title)
    return sorted(articles)


def problems(html: str) -> list[str]:
    """What is wrong with a render, by name; empty when nothing is."""
    return [name for sign, name in SIGNS.items() if sign in html or sign.replace("<", "&lt;") in html]


def chosen(articles: Iterable[str], system: Collection[str], everything: bool) -> list[str]:
    """Which readers to parse: the system articles, and a sample of the rest.

    Args:
        articles: Every reader.
        system: Readers that carry the full notice, which are few and each its
            own page, so all of them are parsed.
        everything: Parse every reader.
    """
    pages = sorted(articles)
    if everything:
        return pages
    system_set = set(system)
    rest = [one for one in pages if one not in system_set]
    step = max(1, len(rest) // SAMPLE)
    return [one for one in pages if one in system_set] + rest[::step][:SAMPLE]


def named_lists(text: str) -> dict[str, list[dict[str, object]]]:
    """Every list of rows a data page holds, by name: its top-level lists and its tables' rows.

    A table is named ``table:<name>`` and a top-level list by its key.
    """
    try:
        document = json.loads(text)
    except ValueError:
        return {}
    if not isinstance(document, dict):
        return {}
    found: dict[str, list[dict[str, object]]] = {}
    for key, value in document.items():
        if key == "_tables" and isinstance(value, dict):
            for name, table in value.items():
                if isinstance(table, dict) and isinstance(table.get("rows"), list):
                    found[f"table:{name}"] = table["rows"]
        elif isinstance(value, list) and value and all(isinstance(one, dict) for one in value):
            found[key] = value
    return found


def _rows(text: str) -> list[list[dict[str, object]]]:
    """Every list of rows a data page holds."""
    return list(named_lists(text).values())


def _strings(value: object, into: set[str]) -> None:
    if isinstance(value, str):
        if 0 < len(value) <= 80:
            into.add(value)
    elif isinstance(value, dict):
        for one in value.values():
            _strings(one, into)
    elif isinstance(value, list):
        for one in value:
            _strings(one, into)


#: Fields that only say where a row sits in a list. A row whose position alone moved shows the same
#: values, so it cannot break a page that did not break before.
ORDER_FIELDS = frozenset({"ordering", "slabOrder", "order"})


def _plain(value: object) -> object:
    """A whole float as its integer (the wiki lays JSON out again, so ``-1.0`` comes back ``-1``), without the order fields."""
    if isinstance(value, float) and value.is_integer():
        return int(value)
    if isinstance(value, dict):
        return {k: _plain(v) for k, v in value.items() if k not in ORDER_FIELDS}
    if isinstance(value, list):
        return [_plain(v) for v in value]
    return value


def changed_names(old_text: str, new_text: str) -> tuple[set[str], set[str]]:
    """What a data page's change touches: every text of the rows that differ, and every ``name`` it holds.

    A row that is in one text and not the other differs, whichever way round the rows are
    ordered. The first set is what names the pages that show those rows; the second is every
    row name of either text, which tells a page about one row from one that lists many.
    """
    old_lists, new_lists = _rows(old_text), _rows(new_text)
    touched: set[str] = set()
    names: set[str] = set()
    for old, new in zip(old_lists, new_lists, strict=False):
        before = {json.dumps(_plain(r), sort_keys=True): r for r in old}
        after = {json.dumps(_plain(r), sort_keys=True): r for r in new}
        for key in before.keys() ^ after.keys():
            _strings(before.get(key) or after.get(key), touched)
        for row in (*old, *new):
            if isinstance(row.get("name"), str):
                names.add(str(row["name"]))
    return touched, names


def _table_names(old_text: str, new_text: str) -> tuple[set[str], bool]:
    """The tables whose rows differ, and whether the change is in a list a table does not declare.

    The flag is True where a top-level list changed: a module that draws it reads it by a
    key no article names, so every article drawing the page is a reader of the change.
    """
    old, new = named_lists(old_text), named_lists(new_text)
    tables: set[str] = set()
    undeclared = False
    for name in old.keys() | new.keys():
        before = {json.dumps(_plain(r), sort_keys=True) for r in old.get(name, [])}
        after = {json.dumps(_plain(r), sort_keys=True) for r in new.get(name, [])}
        if before != after:
            if name.startswith("table:"):
                tables.add(name.removeprefix("table:"))
            else:
                undeclared = True
    return tables, undeclared


def read_in_batches(wiki: Wiki, titles: Sequence[str], size: int = 50) -> dict[str, str | None]:
    """The text of each page, read ``size`` titles to a call (the wiki's limit)."""
    found: dict[str, str | None] = {}
    for start in range(0, len(titles), size):
        found.update(wiki.read_many(titles[start : start + size]))
    return found


#: The fields that name a row, the strings an article quotes to show it.
KEY_FIELDS = ("name", "internalName", "internalname", "id", "key", "Name", "NameKey")


def changed_keys(old_text: str, new_text: str) -> set[str]:
    """The names and ids of the rows that differ, on either side: what an article quotes to show one."""
    old_lists, new_lists = _rows(old_text), _rows(new_text)
    keys: set[str] = set()
    for old, new in zip(old_lists, new_lists, strict=False):
        before = {json.dumps(_plain(r), sort_keys=True): r for r in old}
        after = {json.dumps(_plain(r), sort_keys=True): r for r in new}
        for key in before.keys() ^ after.keys():
            row = before.get(key) or after.get(key) or {}
            keys.update(str(row[f]) for f in KEY_FIELDS if isinstance(row.get(f), (str, int)) and str(row[f]))
    return keys


def affected(
    readers: Iterable[str],
    old_text: str,
    new_text: str,
    item_names: dict[str, str],
    texts: Callable[[Sequence[str]], Mapping[str, str | None]] | None = None,
) -> list[str]:
    """The readers of a data page worth rendering before and after it changes: those a changed row reaches, and no others.

    A page that shows one row (an item, an enemy) is kept only when a changed row names it;
    ``item_names`` turns the item ids a row holds into the pages' names. Any other page is kept
    only when its text quotes a changed row's name or id, or names a table that changed
    (``texts`` reads a batch of pages, as ``Wiki.read_many`` does; a page it cannot read is kept).
    **No page nothing reaches is sampled.** A list page that draws every row without naming one
    is not found this way; ``--scan-all`` is the sweep for it.
    """
    touched, names = changed_names(old_text, new_text)
    tables, _undeclared = _table_names(old_text, new_text)
    wanted = tables | changed_keys(old_text, new_text)
    needle = re.compile("|".join(rf"(?<!\w){re.escape(one)}(?!\w)" for one in sorted(wanted)), re.IGNORECASE) if wanted else None
    named = {item_names[one] for one in touched if one in item_names} | touched
    entity_pages = names | set(item_names.values())
    kept: list[str] = []
    others: list[str] = []
    for page in sorted(readers):
        if page in named:
            kept.append(page)
        elif page not in entity_pages:
            others.append(page)
    if texts is None:
        return sorted(kept + others)
    read = texts(others) if others else {}
    for page in others:
        text = read.get(page) or ""
        if not text or (needle is not None and needle.search(text)):
            kept.append(page)
    return sorted(kept)


@dataclass(frozen=True)
class TableChange:
    """How one list of rows differs between the live page and the new one."""

    name: str
    before: int
    after: int
    added: tuple[str, ...]
    removed: tuple[str, ...]
    changed: tuple[str, ...]
    #: ``<row>: <field>`` for each field of a row on both sides that held a value and now is missing or null.
    lost: tuple[str, ...] = ()


def _row_id(row: dict[str, object], index: int) -> str:
    for key in ("name", "internalName", "id", "key", "Name", "NameKey"):
        if isinstance(row.get(key), (str, int)) and str(row[key]):
            return str(row[key])
    return f"#{index}"


def table_changes(old_text: str, new_text: str) -> list[TableChange]:
    """Every table, list and key that differs, with the rows added, removed and changed.

    A row is identified by its name (or id, or key); a row present on both sides with different
    values is *changed*, one on a single side is *added* or *removed*. Order alone is not a change.
    """
    old, new = named_lists(old_text), named_lists(new_text)
    found: list[TableChange] = []
    for name in sorted(old.keys() | new.keys()):
        before = {json.dumps(_plain(r), sort_keys=True): _row_id(r, i) for i, r in enumerate(old.get(name, []))}
        after = {json.dumps(_plain(r), sort_keys=True): _row_id(r, i) for i, r in enumerate(new.get(name, []))}
        gone = [before[k] for k in before.keys() - after.keys()]
        fresh = [after[k] for k in after.keys() - before.keys()]
        both = set(gone) & set(fresh)
        if not gone and not fresh:
            continue
        found.append(
            TableChange(
                name, len(old.get(name, [])), len(new.get(name, [])),
                tuple(sorted(set(fresh) - both)), tuple(sorted(set(gone) - both)), tuple(sorted(both)),
                _lost(old.get(name, []), new.get(name, []), both),
            )
        )
    return found


def _lost(old: list[dict[str, object]], new: list[dict[str, object]], rows: set[str]) -> tuple[str, ...]:
    """``<row>: <field>`` for each field of ``rows`` that held a value on the live page and the new page drops or nulls."""
    before = {_row_id(r, i): r for i, r in enumerate(old)}
    after = {_row_id(r, i): r for i, r in enumerate(new)}
    found: list[str] = []
    for row in sorted(rows):
        was, now = before.get(row), after.get(row)
        if was is None or now is None:
            continue
        found.extend(f"{row}: {field}" for field, value in was.items() if value is not None and now.get(field) is None)
    return tuple(found)


#: A table that loses at least this share of its rows is flagged whatever the build changed.
LOSS_SHARE = 0.5


def flags(changes: Iterable[TableChange], expected: bool) -> list[str]:
    """What in a page's diff is outside what the run expects, as lines.

    Args:
        changes: The page's :func:`table_changes`.
        expected: Whether anything the page reads changed between the two builds.
    """
    out: list[str] = []
    listed = list(changes)
    if listed and not expected:
        out.append("differs although nothing it reads changed between the builds")
    for one in listed:
        if one.before and one.after <= one.before * (1 - LOSS_SHARE):
            out.append(f"{one.name}: {one.before} rows fall to {one.after}")
        out.extend(f"{one.name}: {lost} goes from a value to none" for lost in one.lost)
    return out


def describe(changes: Iterable[TableChange], examples: int = 4) -> list[str]:
    """One line per changed table: the row counts and the first few rows of each kind."""
    lines: list[str] = []
    for one in changes:
        parts = []
        for label, rows in (("added", one.added), ("removed", one.removed), ("changed", one.changed)):
            if rows:
                shown = ", ".join(rows[:examples]) + (f", +{len(rows) - examples} more" if len(rows) > examples else "")
                parts.append(f"{len(rows)} {label} ({shown})")
        lines.append(f"{one.name}: {one.before} -> {one.after} rows; " + "; ".join(parts))
    return lines


def would_break(
    wiki: Wiki, page: DataPage, titles: Iterable[str], note: Callable[[str], None] = lambda _: None
) -> dict[str, list[str]]:
    """The problems each page would show with ``page``'s new text that it does not show now, by title.

    A page is rendered once with the new data. Only where that render has a problem is it rendered
    again as it stands, to tell the new data's problems from the ones the page already shows.
    """

    def check(title: str) -> list[str]:
        note(title)
        text = wiki.read(title)
        if text is None:
            return []
        then = problems(_retried(lambda: wiki.rendered_with(title, text, page.title, page.text, page.content_model)))
        if not then:
            return []
        now = problems(_retried(lambda: wiki.rendered(title)))
        return [one for one in then if one not in now]

    ordered = list(titles)
    with ThreadPoolExecutor(WORKERS) as pool:
        results = list(pool.map(check, ordered))
    return {title: new for title, new in zip(ordered, results, strict=True) if new}


def scan(
    wiki: Wiki, titles: Iterable[str], note: Callable[[str], None] = lambda _: None
) -> dict[str, list[str]]:
    """Parse each page and return the problems found, by title."""

    def check(title: str) -> list[str]:
        note(title)
        return problems(_retried(lambda: wiki.rendered(title)))

    ordered = list(titles)
    with ThreadPoolExecutor(WORKERS) as pool:
        results = list(pool.map(check, ordered))
    return {title: bad for title, bad in zip(ordered, results, strict=True) if bad}
