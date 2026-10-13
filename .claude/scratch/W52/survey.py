"""Read-only survey: every note compared with the cell the module draws, the reach of the default
notes reader, the subjects' own note templates, and the written item sources that repeat a game source.

    python .claude/scratch/W52/survey.py --sections-root DIR [--out survey.json]
"""

from __future__ import annotations

import argparse
import collections
import json
import pathlib
import re
import sys
from typing import Any

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / ".claude" / "scratch"))

import idleonwikibot.subjects  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from idleonwikibot.core.wiki.notes import OWN_FIELDS, note_calls  # noqa: E402
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.core.wiki.subject import Table, discover, expanded  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402
from notes_audit import CARGO, PRESENTATION, TEMPLATES, notes_pages, read_all  # noqa: E402

SUFFIX = {"k": 1e3, "m": 1e6, "b": 1e9, "t": 1e12, "q": 1e15, "qq": 1e18}


def plain(text: str) -> str:
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"\{\{\s*(?:Numdisplay|Chancedisplay|nd|cd)\s*\|([^|}]*)[^}]*\}\}", r"\1", text, flags=re.I)
    text = re.sub(r"\[\[(?:File|Image):[^\]]*\]\]", " ", text, flags=re.I)
    text = re.sub(r"\[\[[^\]|]*\|([^\]]*)\]\]", r"\1", text)
    text = re.sub(r"\[\[([^\]]*)\]\]", r"\1", text)
    for _ in range(3):
        text = re.sub(r"\{\{[^{}|]*\|?([^{}]*)\}\}", lambda m: " ".join(
            one for one in m.group(1).split("|") if "=" not in one), text)
    text = re.sub(r"<[^>]+>", " ", text).replace("'''", "").replace("''", "").replace("&nbsp;", " ")
    return re.sub(r"\s+", " ", text).strip()


def numbers(text: str) -> set[float]:
    found = set()
    for value, suffix in re.findall(r"(\d+(?:,\d{3})*(?:\.\d+)?(?:e[+-]?\d+)?)\s*(qq|[kmbtq])?\b", text.lower()):
        try:
            found.add(round(float(value.replace(",", "")) * SUFFIX.get(suffix, 1), 6))
        except ValueError:
            continue
    return found


def flatten(value: Any, out: list[Any]) -> None:
    if isinstance(value, dict):
        for one in value.values():
            flatten(one, out)
    elif isinstance(value, list):
        for one in value:
            flatten(one, out)
    elif value not in (None, ""):
        out.append(value)


def data_numbers(values: list[Any]) -> set[float]:
    found: set[float] = set()
    for one in values:
        if isinstance(one, bool):
            continue
        if isinstance(one, (int, float)):
            for scaled in (one, one * 100, one / 100, 1 / one if one else 0):
                found.add(round(float(scaled), 6))
        else:
            found |= numbers(str(one))
    return found


def norm(text: str) -> str:
    return re.sub(r"[^a-z0-9%]+", " ", text.lower().replace("_", " ")).strip()


def snake(name: str) -> str:
    return re.sub(r"(?<=[a-z0-9])([A-Z])", r"_\1", name).lower()


def fields_of(declared: dict[str, Any], column: str, row: dict[str, Any]) -> list[str] | None:
    """The row fields a column draws, or None where the column is the module's own."""
    if "columns" in declared:
        for one in declared["columns"]:
            if one.get("id") == column:
                if one.get("kind") == "note":
                    return []
                names = [one["field"]] if one.get("field") else []
                names += [v["field"] for v in one.values() if isinstance(v, dict) and isinstance(v.get("field"), str)]
                return names
        return None
    found = [one for one in (column, snake(column), column.lower()) if one in row]
    found += [key for key in row if key.startswith(snake(column) + "_") and not key.endswith("_file")]
    return list(dict.fromkeys(found)) or None


def classify(note: str, values: list[Any]) -> str:
    said = plain(note)
    drawn = " ".join(str(one) for one in values)
    if norm(said) == norm(drawn) or norm(said) in {norm(str(one)) for one in values}:
        return "same"
    said_numbers = numbers(said)
    if said_numbers:
        have = data_numbers(values)
        return "numbers match" if said_numbers <= have else "numbers differ"
    return "words differ"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--version", default="1.22")
    parser.add_argument("--sections-root", type=pathlib.Path, required=True)
    parser.add_argument("--out", type=pathlib.Path, default=pathlib.Path(__file__).with_name("survey.json"))
    args = parser.parse_args()

    wiki = Wiki(DEFAULT_API)
    titles = notes_pages(wiki)
    texts = read_all(wiki, titles)
    source = Source.for_version(Version(args.version, args.sections_root))

    # Every declared table each notes page serves.
    served: dict[str, dict[str, tuple[str, dict[str, Any]]]] = collections.defaultdict(dict)
    default_pages: dict[str, str] = {}
    for subject in discover(idleonwikibot.subjects):
        built = subject(source, args.version)
        default_pages[built.notes_page()] = subject.__name__
        try:
            tables = built.tables()
        except Exception as error:  # noqa: BLE001 -- a subject this build cannot make is listed
            print("NOT BUILT", subject.__name__, type(error).__name__)
            continue
        for name, table in tables.items():
            if not isinstance(table, Table):
                continue
            notes = built.notes_of(table)
            # A table declared without notes is still read by its module from the subject's page.
            page = built.notes_page() if notes is None else notes.page
            if notes is not None and notes.template != "TableNote":
                continue
            try:
                declared = built.declare(name, table)
            except Exception as error:  # noqa: BLE001
                print("NOT DECLARED", subject.__name__, name, type(error).__name__)
                continue
            served[page][name] = (subject.__name__ + ("" if notes else " (notes=False)"),
                                  declared | {"rows": expanded(declared)})

    values: list[dict[str, Any]] = []
    unmatched: list[dict[str, Any]] = []
    for page, text in texts.items():
        calls, _ = note_calls(text)
        for call in calls:
            if len(call.args) < 2:
                continue
            table, key = call.args[0], call.args[1]
            where = {"page": page, "table": table, "row": key, "line": call.line}
            if table not in served.get(page, {}):
                unmatched.append(where | {"why": "no declared table on this page", "fields": sorted(call.named)})
                continue
            if key.startswith("before "):
                continue
            subject, declared = served[page][table]
            row = next((one for one in declared["rows"] if str(one.get(declared["key"])) == key), None)
            if row is None:
                unmatched.append(where | {"why": "no row", "fields": sorted(call.named)})
                continue
            for column, note in call.named.items():
                if not note or column in OWN_FIELDS or column in PRESENTATION or column.endswith("_tip"):
                    continue
                names = fields_of(declared, column, row)
                if names is None:
                    drawn = []
                    flatten(row, drawn)
                    values.append(where | {"subject": subject, "column": column, "note": note, "fields": "row",
                                           "drawn": [one for one in drawn if isinstance(one, str)][:6],
                                           "class": "row-wide " + classify(note, drawn)})
                    continue
                if not names:
                    continue
                drawn: list[Any] = []
                for one in names:
                    flatten(row.get(one), drawn)
                found = classify(note, drawn) if drawn else "fills empty"
                values.append(where | {"subject": subject, "column": column, "note": note, "fields": names,
                                       "drawn": drawn[:8], "class": found})

    # Notes pages the default reader reaches with no subject behind them.
    orphan_pages = [one for one in titles if one.startswith("Data:") and one not in served
                    and one not in default_pages and any(note_calls(texts.get(one, ""))[0])]

    # Every note template: calls, parameters used, and the template's own parameters.
    template_use: dict[str, Any] = {}
    sources = wiki.read_many(["Template:" + one for one in TEMPLATES])
    for template in TEMPLATES:
        fields: collections.Counter[str] = collections.Counter()
        calls_n, pages_n = 0, 0
        for text in texts.values():
            calls = note_calls(text, template)[0]
            calls_n += len(calls)
            pages_n += bool(calls)
            for call in calls:
                fields.update(k for k, v in call.named.items() if v)
        body = sources.get("Template:" + template) or ""
        template_use[template] = {"calls": calls_n, "pages": pages_n, "fields": dict(fields.most_common()),
                                  "params": sorted(set(re.findall(r"\{\{\{\s*([^|{}]+?)\s*[|}]", body))),
                                  "cargo": template in CARGO}

    # Written item sources beside the game's sources for the same item.
    written: list[dict[str, Any]] = []
    rows = json.loads(wiki.read("Module:ItemSource/data.json"))["sources"]
    by_item: dict[str, list[dict[str, Any]]] = collections.defaultdict(list)
    for one in rows:
        by_item[source.item_name(one["item"])].append(one)
    for page in wiki.embedded_in("Template:ItemWrittenSourceStore"):
        text = wiki.read(page) or ""
        for call in note_calls(text, "ItemWrittenSourceStore")[0]:
            item = call.named.get("Item", page)
            game = by_item.get(item, [])
            words = set(norm(" ".join(call.named.get(k, "") for k in ("Source", "Link", "Category"))).split())
            overlap = [g for g in game if words & set(norm(f"{g.get('name', '')} {g.get('kind', '')}").split()) - {"the", "of"}]
            written.append({"page": page, "item": item, "written": call.named,
                            "game": [{k: g.get(k) for k in ("kind", "name", "reference", "origin")} for g in game],
                            "overlap": [{k: g.get(k) for k in ("kind", "name", "reference")} for g in overlap]})

    report = {"values": values, "unmatched": unmatched, "orphan_pages": orphan_pages,
              "templates": template_use, "written": written}
    args.out.write_text(json.dumps(report, indent=1, ensure_ascii=False, default=str), encoding="utf-8")
    counts = collections.Counter(one["class"] for one in values)
    print(f"{len(texts)} pages; column notes {len(values)}: {dict(counts)}")
    print(f"unmatched calls {len(unmatched)}: {dict(collections.Counter(one['why'] for one in unmatched))}")
    print(f"orphan notes pages {orphan_pages}")
    for name, one in template_use.items():
        print(f"  {name}: {one['calls']} calls on {one['pages']} pages; fields {one['fields']}; params {one['params']}")
    print(f"written sources {len(written)}; overlapping a game source {sum(bool(one['overlap']) for one in written)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
