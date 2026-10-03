"""Inventory of every hand-written table in the wiki's main namespace (W6, part 1).

Read-only. Every request is a `query`, `cargotables`, `cargofields` or
`cargoquery` against `api.php`, one at a time, pages 50 to a call. Nothing is
written to the wiki and nothing logs in.

Stages, each cached under ``generated/cache/w6_inventory/`` so a rerun can
re-count without re-reading:

    fetch     every non-redirect article: wikitext, size, last editor and date
    wiki      the row templates: their wikitext, callers, and the Cargo tables
              they fill; every Cargo table and the pages that query it
    measure   every table on every article, its kind, and for kind 1 its rows
              against the repository on the game build
    write     .claude/context/state/wiki-tables.json and .md

Usage::

    python .claude/scratch/w6_inventory.py [--refresh] [--sections ROOT]
                                           [--version 1.22] [--no-write]

``--refresh`` reads the wiki again; without it the cached reads are used where
present. The counts are printed either way.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from idleonwikibot.core.wiki.client import BATCH, DEFAULT_API, Wiki  # noqa: E402

CACHE = ROOT / "generated" / "cache" / "w6_inventory"
STATE = ROOT / ".claude" / "context" / "state"
MAIN_SECTIONS = Path(
    r"C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\generated\sections"
)
PAUSE = 0.2


# ----------------------------------------------------------------------------
# Reading the wiki
# ----------------------------------------------------------------------------


def call(w: Wiki, data: dict[str, str]) -> dict[str, Any]:
    time.sleep(PAUSE)
    return w._call(data)


def all_titles(w: Wiki, namespace: int = 0) -> list[str]:
    titles: list[str] = []
    cont: dict[str, str] = {}
    while True:
        got = call(
            w,
            {
                "action": "query",
                "list": "allpages",
                "apnamespace": str(namespace),
                "apfilterredir": "nonredirects",
                "aplimit": "500",
                **cont,
            },
        )
        titles += [p["title"] for p in got["query"]["allpages"]]
        if "continue" not in got:
            return titles
        cont = {k: v for k, v in got["continue"].items() if k != "continue"}


def read_batch(w: Wiki, titles: list[str]) -> dict[str, dict[str, Any]]:
    """Content, size, revid, last editor and date for up to BATCH titles.

    The API stops filling content when a batch is large and answers the rest on
    a continuation; those pages are asked for again, fewer to a call.
    """
    out: dict[str, dict[str, Any]] = {}
    pending = list(titles)
    while pending:
        chunk, pending = pending[:BATCH], pending[BATCH:]
        got = call(
            w,
            {
                "action": "query",
                "prop": "revisions|info",
                "rvprop": "content|ids|user|timestamp|size",
                "rvslots": "main",
                "titles": "|".join(chunk),
            },
        )
        norm = {n["to"]: n["from"] for n in got["query"].get("normalized", [])}
        short: list[str] = []
        for page in got["query"]["pages"].values():
            title = norm.get(page["title"], page["title"])
            revs = page.get("revisions") or []
            if "missing" in page:
                continue
            if not revs or "slots" not in revs[0]:
                short.append(title)
                continue
            rev = revs[0]
            out[title] = {
                "text": rev["slots"]["main"].get("*", ""),
                "size": rev.get("size", page.get("length")),
                "revid": rev["revid"],
                "user": rev.get("user", ""),
                "timestamp": rev.get("timestamp", ""),
            }
        if short:
            if len(chunk) == 1:
                raise RuntimeError(f"{chunk[0]}: no content returned")
            # Re-ask with half as many to a call.
            half = max(1, len(short) // 2)
            for i in range(0, len(short), half):
                out.update(read_batch(w, short[i : i + half]))
    return out


def embedded_in(w: Wiki, title: str) -> list[str]:
    pages: list[str] = []
    cont: dict[str, str] = {}
    while True:
        got = call(
            w,
            {
                "action": "query",
                "list": "embeddedin",
                "eititle": title,
                "eilimit": "500",
                **cont,
            },
        )
        pages += [p["title"] for p in got["query"]["embeddedin"]]
        if "continue" not in got:
            return pages
        cont = {k: v for k, v in got["continue"].items() if k != "continue"}


def search_source(w: Wiki, phrase: str) -> list[str]:
    """Titles whose wikitext holds ``phrase``, in any namespace."""
    pages: list[str] = []
    cont: dict[str, str] = {}
    while True:
        got = call(
            w,
            {
                "action": "query",
                "list": "search",
                "srsearch": f'insource:"{phrase}"',
                "srnamespace": "*",
                "srwhat": "text",
                "srlimit": "500",
                **cont,
            },
        )
        pages += [p["title"] for p in got["query"]["search"]]
        if "continue" not in got:
            return pages
        cont = {k: v for k, v in got["continue"].items() if k != "continue"}


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def save_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=1), encoding="utf-8")


def fetch_articles(w: Wiki, refresh: bool) -> dict[str, dict[str, Any]]:
    path = CACHE / "articles.json"
    if path.is_file() and not refresh:
        return load_json(path)
    titles = all_titles(w)
    pages: dict[str, dict[str, Any]] = {}
    for i in range(0, len(titles), BATCH):
        pages.update(read_batch(w, titles[i : i + BATCH]))
        print(f"  read {min(i + BATCH, len(titles))}/{len(titles)}", file=sys.stderr)
    result = {"listed": len(titles), "fetched_at": time.strftime("%Y-%m-%d"),
              "pages": pages, "unread": sorted(set(titles) - set(pages))}
    save_json(path, result)
    return result


# ----------------------------------------------------------------------------
# Parsing wikitext tables
# ----------------------------------------------------------------------------

COMMENT = re.compile(r"<!--.*?(?:-->|$)", re.S)
HEADING = re.compile(r"^(={2,6})\s*(.*?)\s*\1\s*$")
MASK = "\x01"  # stands for a newline inside a template call


def strip_comments(text: str) -> str:
    return COMMENT.sub("", text)


HTML_CELL = re.compile(r"<(t[dh])((?:\s[^>]*)?)>(.*?)(?=<t[dh][\s>]|</tr>|<tr[\s>]|</table>|$)", re.S | re.I)


def html_tables_as_markup(text: str) -> str:
    """Tables written as HTML tags, rewritten as ``{|`` markup for the parser.

    Each tag starts a line of its own: ``<table>`` as ``{|``, ``<caption>`` as
    ``|+``, ``<tr>`` as ``|-``, ``<th>`` as ``!``, ``<td>`` as ``|``, the cell's
    attributes before a single pipe. Line numbers after a rewritten table move.
    """
    if "<table" not in text.lower():
        return text
    nl = "\n"

    def one(m: re.Match[str]) -> str:
        inner = m.group(2)
        inner = re.sub(r"<caption[^>]*>(.*?)</caption>",
                       lambda c: nl + "|+ " + c.group(1).replace(nl, " ") + nl, inner,
                       flags=re.S | re.I)
        def cell(c: re.Match[str]) -> str:
            mark = "!" if c.group(1).lower() == "th" else "|"
            attrs = c.group(2).strip()
            body = re.sub(r"</t[dh]>\s*$", "", c.group(3).strip(), flags=re.I).replace(nl, " ")
            return nl + (f"{mark} {attrs} | {body}" if attrs else f"{mark} {body}") + nl

        inner = HTML_CELL.sub(cell, inner)
        inner = re.sub(r"<tr(\s[^>]*)?>", nl + "|-" + nl, inner, flags=re.I)
        inner = re.sub(r"</tr>", "", inner, flags=re.I)
        inner = re.sub(r"\n\s*\n", nl, inner)
        return nl + "{| " + m.group(1).strip() + inner + nl + "|}" + nl
    return re.sub(r"<table((?:\s[^>]*)?)>(.*?)</table>", one, text, flags=re.S | re.I)


def template_spans(text: str) -> list[tuple[int, int]]:
    """Top-level ``{{ ... }}`` spans, as (start, end) offsets."""
    spans: list[tuple[int, int]] = []
    depth = 0
    start = 0
    i = 0
    n = len(text)
    while i < n:
        if text.startswith("{{", i):
            if depth == 0:
                start = i
            depth += 1
            i += 2
        elif text.startswith("}}", i) and depth > 0:
            depth -= 1
            i += 2
            if depth == 0:
                spans.append((start, i))
        else:
            i += 1
    return spans


def masked(text: str) -> tuple[str, list[tuple[int, int]]]:
    """The text with newlines inside template calls replaced, and the spans."""
    spans = template_spans(text)
    chars = list(text)
    for a, b in spans:
        for j in range(a, b):
            if chars[j] == "\n":
                chars[j] = MASK
    return "".join(chars), spans


def split_top(text: str, sep: str) -> list[str]:
    """Split on ``sep`` outside ``{{ }}`` and ``[[ ]]``."""
    parts: list[str] = []
    depth_t = depth_l = 0
    cur = 0
    i = 0
    n = len(text)
    while i < n:
        if text.startswith("{{", i):
            depth_t += 1
            i += 2
            continue
        if text.startswith("}}", i) and depth_t:
            depth_t -= 1
            i += 2
            continue
        if text.startswith("[[", i):
            depth_l += 1
            i += 2
            continue
        if text.startswith("]]", i) and depth_l:
            depth_l -= 1
            i += 2
            continue
        if not depth_t and not depth_l and text.startswith(sep, i):
            parts.append(text[cur:i])
            i += len(sep)
            cur = i
            continue
        i += 1
    parts.append(text[cur:])
    return parts


def template_name(call_text: str) -> str:
    inner = call_text[2:-2] if call_text.endswith("}}") else call_text[2:]
    name = split_top(inner, "|")[0].replace(MASK, " ").strip()
    name = name.replace("_", " ")
    if name.lower().startswith("template:"):
        name = name[9:]
    if name and not name.startswith("#"):
        name = name[0].upper() + name[1:]
    return re.sub(r"\s+", " ", name)


def template_args(call_text: str) -> tuple[list[str], dict[str, str]]:
    inner = call_text[2:-2] if call_text.endswith("}}") else call_text[2:]
    parts = split_top(inner.replace(MASK, "\n"), "|")[1:]
    pos: list[str] = []
    named: dict[str, str] = {}
    for part in parts:
        m = re.match(r"\s*([^=\[\]{}<>|]+?)\s*=(.*)$", part, re.S)
        if m:
            named[m.group(1).strip()] = m.group(2).strip()
        else:
            pos.append(part.strip())
    return pos, named


FILE_LINK = re.compile(
    r"\[\[\s*(?:File|Image)\s*:\s*([^|\]]+?)(?:\.\w{3,4})?\s*(?:\|[^\]]*)?\]\]", re.I
)


def clean(text: str, keep_files: bool = False) -> str:
    """Readable text of a cell: links, templates and markup reduced to words.

    A template call stands for the values of its arguments.
    """
    text = text.replace(MASK, " ")

    def file_text(m: re.Match[str]) -> str:
        return " " + m.group(1).replace("_", " ") + " " if keep_files else " "

    text = FILE_LINK.sub(file_text, text)
    for _ in range(6):
        new = re.sub(r"\{\{\{[^{}]*\}\}\}", " ", text)
        new = re.sub(
            r"\{\{([^{}]*)\}\}",
            lambda m: " "
            + " ".join(
                re.sub(r"^\s*[\w ]+?\s*=", "", p) for p in m.group(1).split("|")[1:]
            )
            + " ",
            new,
        )
        if new == text:
            break
        text = new
    text = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", text)
    text = re.sub(r"\[https?://\S+\s*([^\]]*)\]", r"\1", text)
    text = re.sub(r"<br\s*/?>", " ", text, flags=re.I)
    text = re.sub(r"<[^>]+>", " ", text)
    text = text.replace("'''", "").replace("''", "")
    text = re.sub(r"&nbsp;|&#160;", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def norm(text: str) -> str:
    """Lower case, apostrophes dropped, everything else not a letter or digit a space."""
    text = text.lower().replace("_", " ").replace("&#039;", "'").replace("&#39;", "'")
    text = re.sub(r"[’'`]", "", text)
    text = re.sub(r"[^0-9a-z]+", " ", text)
    return text.strip()


ATTRS = re.compile(r"\s*(?:[\w-]+\s*=\s*(?:\"[^\"]*\"|'[^']*'|[^\s|]+)\s*)+")


def cell_content(cell: str) -> str:
    """A cell without its attributes (``style="x" | content``)."""
    parts = split_top(cell, "|")
    if len(parts) >= 2 and ATTRS.fullmatch(parts[0]):
        return "|".join(parts[1:])
    return cell


@dataclass
class Row:
    cells: list[str] = field(default_factory=list)
    headers: list[str] = field(default_factory=list)
    template: str | None = None
    args: list[str] = field(default_factory=list)


@dataclass
class Table:
    start: int
    line: int
    heading: str
    attrs: str
    caption: str = ""
    columns: list[str] = field(default_factory=list)
    rows: list[Row] = field(default_factory=list)
    opened_by: str = "{|"
    nested_in: str | None = None
    closed: bool = False
    bare_calls: int = 0  # row-template calls with no arguments: content in the template


def unpipe(text: str) -> str:
    """Table markup written through the pipe templates, as plain markup."""
    return (
        text.replace("{{!}}-", "|-")
        .replace("{{!-}}", "|-")
        .replace("{{!!}}", "||")
        .replace("{{!}}", "|")
        .replace("{{=}}", "=")
    )


def nested_tables(
    call_text: str, row_templates: dict[str, str], offset: int, heading: str, line: int
) -> list[Table]:
    """Tables written inside the arguments of one template call."""
    inner = unpipe(call_text.replace(MASK, "\n"))[2:-2]
    if not re.search(r"(^|\n|=)\s*\{\|", inner) and not any(
        f"{{{{{name}" in inner for name in row_templates
    ):
        return []
    name = template_name(call_text)
    found: list[Table] = []
    for part in split_top(inner, "|")[1:]:
        m = re.match(r"\s*([^=\[\]{}<>|\n]+?)\s*=", part)
        body = part[m.end():] if m else part
        found += parse_tables(body, row_templates, offset, heading, nested_in=name,
                              base_line=line)
    return found


def parse_tables(
    text: str,
    row_templates: dict[str, str],
    offset: int = 0,
    heading: str = "",
    nested_in: str | None = None,
    base_line: int = 1,
) -> list[Table]:
    """Every table in ``text``, including tables inside template arguments.

    A table is opened by ``{|`` on the page, or by a line of row-template calls
    with no table open: its rows are the run of such calls, closed by ``|}``, a
    heading, or a line of other text.
    """
    body, spans = masked(text)
    span_at = dict(spans)
    tables: list[Table] = []
    stack: list[Table] = []
    implicit: Table | None = None
    pos = 0
    line_no = base_line
    for raw in body.split("\n"):
        line_start = pos
        pos += len(raw) + 1
        here = line_no
        line_no += 1 + raw.count(MASK)
        line = raw.strip()
        lead = len(raw) - len(raw.lstrip())
        h = HEADING.match(line)
        if h and not stack:
            heading = clean(h.group(2))
            implicit = None
            continue
        if line.startswith("{|"):
            implicit = None
            t = Table(offset + line_start + lead, here, heading, clean(line[2:]),
                      nested_in=nested_in)
            tables.append(t)
            stack.append(t)
            continue
        if line.startswith("|}"):
            if stack:
                stack.pop().closed = True
            elif implicit:
                implicit.closed = True
                implicit = None
            continue
        # template calls at the start of the line
        calls: list[tuple[str, str]] = []
        k = lead
        while raw.startswith("{{", k) and (line_start + k) in span_at:
            end = span_at[line_start + k] - line_start
            calls.append((template_name(text[line_start + k : line_start + end]),
                          body[line_start + k : line_start + end]))
            k = end
            while k < len(raw) and raw[k] in " \t":
                k += 1
        only_calls = bool(calls) and k >= len(raw.rstrip())
        roles = [row_templates.get(c[0]) for c in calls]
        if only_calls and any(roles):
            for (name, call_text), role in zip(calls, roles):
                if role == "open":
                    implicit = None
                    t = Table(offset + line_start + lead, here, heading, "",
                              opened_by="{{" + name + "}}", nested_in=nested_in)
                    tables.append(t)
                    stack.append(t)
                elif role == "close":
                    if stack:
                        stack.pop().closed = True
                    implicit = None
                elif role == "row":
                    target = stack[-1] if stack else implicit
                    if target is None:
                        implicit = Table(offset + line_start + lead, here, heading, "",
                                         opened_by="{{" + name + "}}",
                                         nested_in=nested_in)
                        tables.append(implicit)
                        target = implicit
                    pos_args, named = template_args(call_text)
                    target.rows.append(
                        Row(template=name,
                            args=pos_args + [f"{a}={v}" for a, v in named.items()])
                    )
            continue
        # tables written inside template arguments anywhere on the line
        for a, b in spans:
            if line_start <= a < pos:
                tables += nested_tables(body[a:b], row_templates, offset + a,
                                        heading, here)
        if not stack:
            if implicit is not None and line and not only_calls:
                implicit = None
            continue
        t = stack[-1]
        if line.startswith("|+"):
            t.caption = clean(line[2:])
            continue
        if line.startswith("|-"):
            t.rows.append(Row())
            continue
        if not t.rows:
            t.rows.append(Row())
        row = t.rows[-1]
        if line.startswith("!"):
            if row.template is not None:
                t.rows.append(Row())
                row = t.rows[-1]
            for c in split_top(line[1:], "!!"):
                row.headers += [cell_content(x) for x in split_top(c, "||")]
        elif line.startswith("|"):
            if row.template is not None:
                t.rows.append(Row())
                row = t.rows[-1]
            row.cells += [cell_content(c) for c in split_top(line[1:], "||")]
        elif line:
            if row.cells:
                row.cells[-1] += "\n" + raw
            elif row.headers:
                row.headers[-1] += "\n" + raw
            else:
                row.cells.append(raw)
    for t in tables:
        finish(t)
    return tables


def line_start_templates(text: str) -> Counter[str]:
    """Templates called at the start of a line, with their counts."""
    found: Counter[str] = Counter()
    for a, b in template_spans(text):
        if text[text.rfind("\n", 0, a) + 1 : a].strip() == "":
            name = template_name(text[a:b])
            if name and not name.startswith(("#", ":", "/")) and "\\" not in name:
                found[name] += 1
    return found


def finish(t: Table) -> None:
    """Split header rows from data rows and name the columns."""
    data_seen = False
    kept: list[Row] = []
    for r in t.rows:
        if not (r.cells or r.headers or r.template):
            continue
        if r.template:
            if not r.args:
                t.bare_calls += 1
                continue
            data_seen = True
            kept.append(r)
            continue
        if r.headers and not r.cells:
            if not data_seen and not t.columns:
                t.columns = [clean(c) for c in r.headers]
            continue
        data_seen = True
        kept.append(r)
    t.rows = kept




# ----------------------------------------------------------------------------
# The templates the articles call, and the Cargo tables behind them
# ----------------------------------------------------------------------------


def fetch_templates(w: Wiki, articles: dict[str, Any], refresh: bool) -> dict[str, Any]:
    """Wikitext of every template called at the start of a line on an article,
    and of the templates those call at the start of a line in turn."""
    path = CACHE / "templates.json"
    if path.is_file() and not refresh:
        return load_json(path)
    wanted: Counter[str] = Counter()
    for page in articles["pages"].values():
        wanted.update(line_start_templates(strip_comments(page["text"])))
    texts: dict[str, str | None] = {}
    queue = sorted(wanted)
    rounds = 0
    while queue and rounds < 3:
        rounds += 1
        for i in range(0, len(queue), BATCH):
            chunk = queue[i : i + BATCH]
            got = read_batch(w, [f"Template:{n}" for n in chunk])
            for n in chunk:
                texts[n] = got.get(f"Template:{n}", {}).get("text")
        # templates called by those templates, one level at a time
        more: set[str] = set()
        for n in queue:
            body = texts.get(n) or ""
            for m in re.finditer(r"\{\{\s*([^{}|#:\n]+?)\s*(?=\||\}\})", body):
                name = m.group(1).strip().replace("_", " ")
                if name and name[0].isalpha():
                    name = name[0].upper() + name[1:]
                    if name not in texts:
                        more.add(name)
        queue = sorted(more)
    result = {"called": dict(wanted), "texts": texts}
    save_json(path, result)
    return result


def cargo_tables(w: Wiki, refresh: bool) -> dict[str, Any]:
    """Every Cargo table: its fields, its rows, where they are stored from, and
    the pages that query it."""
    path = CACHE / "cargo.json"
    if path.is_file() and not refresh:
        return load_json(path)
    names = call(w, {"action": "cargotables"})["cargotables"]
    out: dict[str, Any] = {}
    for name in names:
        fields = call(w, {"action": "cargofields", "table": name}).get("cargofields", {})
        got = call(
            w,
            {"action": "cargoquery", "tables": name,
             "fields": "COUNT(*)=n,COUNT(DISTINCT _pageName)=pages", "limit": "1"},
        )["cargoquery"]
        n = int(got[0]["title"]["n"]) if got else 0
        pages = int(got[0]["title"]["pages"]) if got else 0
        stored: dict[str, int] = {}
        if 0 < pages <= 50:
            rows = call(
                w,
                {"action": "cargoquery", "tables": name,
                 "fields": "_pageName=page,COUNT(*)=n", "group_by": "_pageName",
                 "limit": "50"},
            )["cargoquery"]
            stored = {r["title"]["page"]: int(r["title"]["n"]) for r in rows}
        out[name] = {"fields": sorted(fields), "rows": n, "pages": pages,
                     "stored_from": stored}
    # every page that runs a query, read and matched against the table names
    runners: set[str] = set()
    for phrase in ("cargo_query", "cargo.query", "cargo_compound_query"):
        runners.update(search_source(w, phrase))
    texts: dict[str, str] = {}
    every = sorted(runners)
    for i in range(0, len(every), BATCH):
        texts.update({t: p["text"] for t, p in read_batch(w, every[i : i + BATCH]).items()})
    lookup = {n.lower(): n for n in out}
    readers: dict[str, set[str]] = defaultdict(set)
    for title, body in texts.items():
        found: set[str] = set()
        for m in re.finditer(r"tables\s*=\s*['\"]?([^|}\n'\"]+)", body):
            for part in re.split(r",|\bjoin\b", m.group(1)):
                word = part.strip().split("=")[0].strip().split(" ")[0]
                if word.lower() in lookup:
                    found.add(lookup[word.lower()])
        for m in re.finditer(r"cargo\.query\(\s*['\"]([^'\"]+)['\"]", body):
            for part in m.group(1).split(","):
                word = part.strip().split("=")[0].strip().split(" ")[0]
                if word.lower() in lookup:
                    found.add(lookup[word.lower()])
        for name in found:
            readers[name].add(title)
    # how many pages show each reader
    shown: dict[str, int] = {}
    for title in sorted({t for v in readers.values() for t in v}):
        if title.startswith(("Template:", "Module:")):
            shown[title] = len(embedded_in(w, title))
    for name, v in out.items():
        v["queried_by"] = {t: shown.get(t) for t in sorted(readers.get(name, ()))}
    result = {"tables": out, "query_pages": len(texts)}
    save_json(path, result)
    return result


# ----------------------------------------------------------------------------
# What each template draws
# ----------------------------------------------------------------------------

#: Templates called once per entry that draw a block rather than a table row,
#: with the entry's data typed into the call.
CARD_TEMPLATES = {
    "Bubble", "Prayer", "Boxdata", "Guildbonus", "DungeonEnemy", "RNGItem",
    "Cardset",
}
#: Templates whose rows are patch notes.
PATCHNOTE = re.compile(r"^Patchnote")


def body_of(texts: dict[str, str | None], name: str) -> str:
    raw = texts.get(name) or ""
    raw = re.sub(r"(?s)<noinclude>.*?(</noinclude>|$)", "", raw)
    return strip_comments(raw)


def template_facts(templates: dict[str, Any]) -> dict[str, dict[str, Any]]:
    """Per template: whether it draws a table row, opens or closes a table,
    stores a Cargo row (and into which table), or draws from a query or module."""
    texts = templates["texts"]
    facts: dict[str, dict[str, Any]] = {}
    for name in texts:
        b = body_of(texts, name)
        calls = {
            template_name(b[a:e]) for a, e in template_spans(b)
        }
        facts[name] = {
            "opens": bool(re.search(r"(^|\n|>)\s*(\{\||\{\{\{!\}\})", b) or "<table" in b),
            "closes": bool(re.search(r"(^|\n|>)\s*(\|\}|\{\{!\}\}\})", b) or "</table" in b),
            "row": bool(re.search(r"(^|\n|>)\s*(\|-|\{\{!\}\}-|\{\{!-\}\})", b)
                        or re.search(r"<tr[\s>]", b)),
            "stores": sorted(set(re.findall(r"cargo_store\s*:\s*_table\s*=\s*([\w ]+?)\s*[|}\n]", b))),
            "queries": "cargo_query" in b,
            "invokes": sorted(set(m.strip() for m in re.findall(r"#invoke:\s*([^|}]+)", b))),
            "calls": sorted(c for c in calls if c in texts),
        }
    # a template that calls a row drawer or a store draws or stores too
    for _ in range(3):
        for name, f in facts.items():
            for c in f["calls"]:
                g = facts.get(c)
                if not g or c == name:
                    continue
                if g["row"] and not g["opens"] and not g["closes"]:
                    f["row"] = True
                for s in g["stores"]:
                    if s not in f["stores"]:
                        f["stores"] = sorted(f["stores"] + [s])
    return facts


#: Templates that store a row but draw no table: an infobox or a note on an
#: entity's own page. Such a call is one entity's record, not a row of a table.
ENTITY_STORES = {
    "InfoEnemy", "InfoItem", "InfoStamp", "InfoCard", "Npc", "Quest",
    "Fishingaccessory", "ItemWrittenSourceStore", "NPCNote", "QuestNote",
    "MainDrops", "ItemSource", "Stampdata", "Mainpage/FeaturesBox",
    "Mainpage/ItemsBox",
}


def template_roles(facts: dict[str, dict[str, Any]]) -> dict[str, str]:
    """``row`` for a template whose calls are rows of data typed into an
    article, ``open`` for one that opens a table the article's rows fill, and
    ``close`` for one that closes it."""
    roles: dict[str, str] = {}
    for name, f in facts.items():
        if name in ENTITY_STORES:
            continue
        opener = f["opens"] and not f["closes"]
        whole = f["opens"] and f["closes"]
        if f["stores"]:
            roles[name] = "row"
        elif opener:
            roles[name] = "open"
        elif whole:
            continue
        elif f["row"]:
            roles[name] = "row"
        elif f["closes"] and not f["opens"] and not (f["queries"] or f["invokes"]):
            roles[name] = "close"
    for name in CARD_TEMPLATES:
        roles[name] = "row"
    return roles


# ----------------------------------------------------------------------------
# The game's rows
# ----------------------------------------------------------------------------

#: Repositories left out of matching: they repeat another repository's rows
#: under other keys, or hold names that are not a subject of their own.
NOT_MATCHED = {
    "DisplayNameRepo", "AssetRepo", "ItemDetailRepo", "SpecificItemRepo",
    "SourceRepo", "UsesRepo", "DetDropsRepo", "CodeGrantRepo",
    "CardDropChanceRepo", "MonsterRepo", "MapNameRepo", "ReadoutRepo",
    "BehaviourRepo", "GameAttributeRepo", "RandoListRepo", "RandoListo2Repo",
    "MapLayoutRepo", "MapSceneRepo", "MapPortalsRepo", "EnemyTableRepo",
    "PetStatRepo", "TalentDetailRepo", "StorageOrderRepo", "SlabItemSortRepo",
    "ItemSetRepo", "DropTableRepo", "SubTableRepo", "SteamAchieveRepo",
}
#: Repositories of entities that other tables name in passing (a cost in
#: items, an area, a monster). A table is matched to one of these only when no
#: other repository names its rows, and it is then a subset, not the table.
REFERENCE = {
    "ItemRepo", "RecipeRepo", "EnemyRepo", "EnemyNavRepo", "MapDataRepo",
    "DeathNoteRepo", "MapRepo", "CardRepo", "SkillRepo", "GameClassRepo",
    "TalentRepo", "ActiveTalentRepo", "NpcRepo", "NpcHeadRepo",
    "QuestNameRepo", "PetRepo", "CompanionRepo", "BossDetailRepo",
    "DungeonEnemyRepo", "RiftMonsterRepo", "CritterRepo", "StatueRepo",
    "IslandInfoRepo", "SeedInfoRepo", "CardSetRepo", "BonusRepo",
    "DungeonPassiveRepo", "ObolRarityRepo", "ObolShapeRepo", "TalentTreeRepo",
    "WeeklyShopRepo", "TitanRepo", "MainQuestRepo", "AccountWideQuestRepo",
}
NAME_FIELDS = ("display_name", "name", "set_name", "shop_name", "battle_name",
               "upgrade_name")
JUNK = re.compile(
    r"(?i)^(filler\w*|blank|placeholder|unused|coming soon|nothing|none|null|na|"
    r"n/a|tbd|(name)+|locked|\?+|-+|0|x)\W*\d*$"
)


def name_like_key(key: str) -> bool:
    return bool(
        re.search(r"[a-z]", key)
        and not re.search(r"\d", key)
        and (" " in key or (key[:1].isupper() and not re.search(r"[a-z][A-Z]", key)))
    )


@dataclass
class GameRepo:
    name: str
    category: str
    rows: list[list[str]]          # per row, its normalised names (may be empty)
    labels: list[str]              # per row, how the game writes it
    words: list[set[str]]          # per row, the words of its text fields
    groups: list[str]              # per row, its group (the key before ":")
    matched: bool                  # whether table columns are matched against it


STOP = set("the and for you your are all per with from that this each when has have not "
           "will can its into more than their get gets any one two".split())


def words_of(text: str) -> set[str]:
    return {w for w in norm(text).split() if len(w) >= 3 and not w.isdigit() and w not in STOP}


def game_index(version: str, sections: Path) -> dict[str, GameRepo]:
    """Every repository on the build: its rows' names and words.

    Rows the repository marks as placeholders are left out, and so are rows
    whose only name repeats an earlier row's.
    """
    import warnings

    from idleonwikibot.repos.base import Loader
    from idleonwikibot.repos.registry import all_repositories
    from idleonwikibot.repos.version import Version

    warnings.filterwarnings("ignore")
    v = Version(version, sections_root=sections)
    loader = Loader.for_version(v)
    out: dict[str, GameRepo] = {}
    from idleonwikibot.core.extract.errors import SectionNotFound

    for cls in all_repositories():
        # A server repository reads a section only the server pass writes;
        # without it the repository holds no rows to match.
        try:
            repo = loader.get(cls)
        except SectionNotFound:
            continue
        rows: list[list[str]] = []
        labels: list[str] = []
        words: list[set[str]] = []
        groups: list[str] = []
        seen: set[str] = set()
        has_field = any(f in type(m).model_fields for _, m in repo.items()[:1]
                        for f in NAME_FIELDS)
        for key, model in repo.items():
            try:
                if repo.is_placeholder(key, model):
                    continue
            except Exception:
                pass
            names = []
            for f in NAME_FIELDS:
                val = getattr(model, f, None)
                if isinstance(val, str) and val.strip():
                    names.append(val)
            if not has_field and name_like_key(key):
                names.append(key)
            normed = []
            for n in names:
                n2 = n.replace("_", " ").strip()
                if JUNK.match(n2) or "{" in n2 and len(n2) < 6:
                    continue
                k = norm(n2)
                if len(k) >= 3 and not k.isdigit():
                    normed.append(k)
            normed = list(dict.fromkeys(normed))
            text = " ".join(
                str(val) for f, val in model.model_dump().items()
                if isinstance(val, str) and f not in ("internal_name", "named_by")
            )
            w = words_of(text.replace("_", " "))
            junk_only = bool(names) and all(
                JUNK.match(n.replace("_", " ").strip()) for n in names)
            if normed:
                if normed[0] in seen:
                    continue
                seen.add(normed[0])
            elif junk_only or not w or JUNK.match(text.strip()):
                continue
            rows.append(normed)
            labels.append(names[0].replace("_", " ").strip() if names else text.strip()[:60])
            words.append(w)
            groups.append(key.split(":")[0] if ":" in key else "")
        if rows:
            matched = cls.__name__ not in NOT_MATCHED and sum(1 for r in rows if r) >= 2
            out[cls.__name__] = GameRepo(cls.__name__, cls.category, rows, labels, words,
                                            groups, matched)
    return out


def name_lookup(game: dict[str, GameRepo]) -> dict[str, list[tuple[str, int]]]:
    idx: dict[str, list[tuple[str, int]]] = defaultdict(list)
    for repo in game.values():
        if not repo.matched:
            continue
        for i, names in enumerate(repo.rows):
            for n in names:
                idx[n].append((repo.name, i))
    return idx


def by_words(t: Table, repo: GameRepo) -> tuple[set[int], set[int]]:
    """Table rows and game rows paired by the words of their text: a game row
    is on the table where a table row holds at least 60% of its words."""
    trows = [words_of(clean(" ".join(row_columns(r)), keep_files=True)) for r in t.rows]
    got_t: set[int] = set()
    got_g: set[int] = set()
    for g, gw in enumerate(repo.words):
        if len(gw) < 2:
            continue
        best, where = 0.0, -1
        for i, tw in enumerate(trows):
            if not tw:
                continue
            score = len(gw & tw) / len(gw)
            if score > best:
                best, where = score, i
        if best >= 0.6:
            got_g.add(g)
            got_t.add(where)
    return got_t, got_g


def names_in(text: str, idx: dict[str, list[tuple[str, int]]]) -> set[tuple[str, int]]:
    """Every game row whose name occurs in ``text`` as whole words."""
    toks = norm(text).split()
    hits: set[tuple[str, int]] = set()
    for i in range(len(toks)):
        for j in range(i + 1, min(len(toks), i + 16) + 1):
            got = idx.get(" ".join(toks[i:j]))
            if got:
                hits.update(got)
    return hits


ROMAN = re.compile(r"m{0,4}(cm|cd|d?c{0,3})(xc|xl|l?x{0,3})(ix|iv|v?i{0,3})")


def numeral(tok: str) -> bool:
    """A number or a valid roman numeral."""
    return tok.isdigit() or (bool(tok) and ROMAN.fullmatch(tok) is not None)


def _other_with_edge(window: list[str], exclude: frozenset[str]) -> bool:
    """Whether the window is another row's name with a number or a stray
    letter beside it (`25 abomination slayer xxvi`)."""
    if len(window) < 2:
        return False
    head, tail = window[0], window[-1]
    return ((numeral(head) or len(head) <= 2) and " ".join(window[1:]) in exclude) or \
        ((numeral(tail) or len(tail) <= 2) and " ".join(window[:-1]) in exclude)


def similar(name: str, text_tokens: list[str],
            exclude: frozenset[str] = frozenset()) -> tuple[float, str]:
    """The closest phrase to ``name`` in the text, same length give or take one
    word, and its similarity. A phrase that is exactly another name in
    ``exclude`` is that row, not this one spelt otherwise."""
    want = name.split()
    best, where = 0.0, ""
    # A name ending in a numeral is one of a series: only a phrase ending in the
    # same numeral, or in a malformed one (`ili` for `iii`), can be it.
    series = numeral(want[-1]) if want else False
    for size in ({len(want)} if series else
                 {max(1, len(want) - 1), len(want), len(want) + 1}):
        for i in range(0, max(1, len(text_tokens) - size + 1)):
            cand = " ".join(text_tokens[i : i + size])
            last = cand.split()[-1] if cand else ""
            if series and last != want[-1] and (
                    numeral(last) or not re.fullmatch(r"[ivxlcdm0-9]+", last)):
                continue
            if exclude and (cand in exclude or _other_with_edge(text_tokens[i : i + size],
                                                               exclude)):
                continue
            sm = SequenceMatcher(None, name, cand, autojunk=False)
            if sm.real_quick_ratio() <= best or sm.quick_ratio() <= best:
                continue
            r = sm.ratio()
            if r > best:
                best, where = r, cand
    return best, where


FUZZY = 0.85


# ----------------------------------------------------------------------------
# Measuring the articles
# ----------------------------------------------------------------------------


def row_columns(row: Row) -> list[str]:
    if row.template:
        return [re.sub(r"^[^=\[\]{}<>|]+?=", "", a, count=1) for a in row.args]
    return row.cells


DONE_IN_W2 = "done in W2"
#: Out of the sweep by the maintainer's decision (2026-09-28).
EXCLUDED = "excluded by the maintainer"


def scope_of(title: str) -> str | None:
    # W2 is done: Module:Caverns draws every Caverns table the game holds, and
    # Module:SailingShips draws Sailing's ship tables. What stays typed there is
    # kept by choice and is not part of the sweep.
    if title == "The Caverns" or title.startswith("The Caverns/"):
        return DONE_IN_W2
    if title == "Sailing" or title.startswith("Sailing/"):
        return DONE_IN_W2
    if title == "Changelog/0.1.20/Items":
        return EXCLUDED
    if title.startswith("Events/") or title == "Events":
        return "W3"
    if title in ("Royal Armory", "Sushi Station", "Pets", "Pet Mart"):
        return "W1"
    return None


def match_table(t: Table, idx: dict[str, list[tuple[str, int]]],
                game: dict[str, GameRepo]) -> dict[str, Any] | None:
    """The repository whose names fill one column of the table, if any."""
    per: dict[tuple[str, int], set[int]] = defaultdict(set)
    per_rows: dict[tuple[str, int], set[int]] = defaultdict(set)
    n = len(t.rows)
    for r_i, row in enumerate(t.rows):
        cols = row_columns(row)
        for c, cell in enumerate(cols[:6]):
            for repo, g_i in names_in(clean(cell, keep_files=True), idx):
                per[(repo, c)].add(r_i)
                per_rows[(repo, c)].add(g_i)
    need = max(2, -(-n // 2))
    best = None
    for tier in (False, True):
        # a subject column names mostly different game rows, one to a row
        cands = [
            (len(per_rows[k]), len(rows), -k[1], k)
            for k, rows in per.items()
            if (k[0] in REFERENCE) == tier and len(rows) >= need
            and (len(rows) < 4 or len(per_rows[k]) >= 0.6 * len(rows))
        ]
        if cands:
            best = max(cands)
            break
    if not best:
        return None
    repo, col = best[3]
    return {"repo": repo, "column": col, "rows_named": sorted(per[(repo, col)]),
            "game_rows": sorted(per_rows[(repo, col)]), "reference": repo in REFERENCE}


# ----------------------------------------------------------------------------
# Kinds
# ----------------------------------------------------------------------------

# ----------------------------------------------------------------------------
# Judgements
# ----------------------------------------------------------------------------
#
# Each rule gives a table's kind and subject where the name matching cannot:
#   kind 1 with ``repo``     the game holds it and the bot has the repository
#   kind 1 with ``needs``    the game holds it and the bot has no repository
#   kind 2                   the wiki keeps what the game lacks (``subject``)
#   kind 3                   the rows are already data (a query or a store)
#   kind 4                   layout or prose
# A rule matches on ``where`` (the heading, a regex), ``cols`` (the column
# names joined with "; ", a regex) or ``index`` (the table's position on the
# page). Rules are tried in order; the first that matches is used.


# Repositories built since a ``needs`` label was written, by that label. A rule
# naming one of these needs is read as naming the repository, and the row
# pairing then measures the table against it.
NOW_HELD = {
    "colosseum waves": "ColosseumRepo",
    "post office orders": "PostOfficeOrderRepo",
    "card pack odds": "CardPackRepo",
    "anvil points": "AnvilPointCostRepo",
    "gaming imports": "GamingImportRepo",
    "gaming plants": "GamingMutationRepo",
    "palette messages": "GamingPaletteTipRepo",
    "dungeon rooms": "DungeonRoomRepo",
    "dungeon jobs": "DungeonJobRepo",
    "flags": "ConstructionFlagRequirementRepo",
    "Minehead opponents": "MineheadOpponentRepo",
    "worship enemy traits": "WorshipWaveRepo",
    "tome bonuses": "TomeBonusRepo",
    "clamworks": "ClamworksUpgradeRepo",
    "VIP library": "TalentLibraryVipRepo",
    "character slot unlocks": "CharacterSlotRepo",
    "forge upgrades": "ForgeUpgradeRepo",
    "boss dialogue": "DialogueLineRepo",
    "family bonuses": "GameClassRepo",
    "summoning battles": "SummoningBattleRepo",
    "Coral Kid upgrades": "CoralKidUpgradeRepo",
    "coral reef fish": "CoralReefFishRepo",
    "Dancing Coral upgrades": "DancingCoralUpgradeRepo",
    "coral reef levels": "TomeEpilogueBonusRepo",
    # Task 10 (merged 2026-10-02).
    "island expeditions": "IslandExpeditionRepo",
    "minigames": "MinigameUpgradeRepo",
    "pet food": "CompanionFoodRepo",
    "kitchen upgrades": "CookingKitchenRepo",
    "gallery": "GallerySlotGradeRepo",
    "MSA bonuses": "MsaBonusRepo",
    "Masterius tasks": "MasterClassTaskRepo",
    "egg rarities": "BreedingEggRarityRepo",
    "breedability": "BreedingHeartRepo",
    "equinox bar": "EquinoxBarRepo",
    "post office streaks": "PostOfficeStreakRepo",
    "sailing chests": "SailingChestTierRepo",
    "ship tiers": "SailingShipFrameRepo",
    "gaming snail": "GamingSnailRankRepo",
    "pet arena waves": "BreedingInfiniteTerritoryRepo",
    "skilling resource nodes": "MonsterRepo",
    "obol rules": "ObolRuleRepo",
    "dungeon summoning": "FrogCauldronStageRepo",
}


def J(kind: int, subject: str, repo: str | None = None, needs: str | None = None,
      **match: Any) -> dict[str, Any]:
    if needs in NOW_HELD:
        repo, needs = NOW_HELD[needs], None
    return {"kind": kind, "subject": subject, "repo": repo, "needs": needs, **match}


FORMULA = "the game's formula (a derived table)"
MASTERY = J(1, "skill mastery bonuses", needs="skill mastery bonuses (The Rift)")

#: Rules applied on every article, before the article's own.
GLOBAL_RULES: list[dict[str, Any]] = [
    {**MASTERY, "cols": r"^Total Level Req"},
    {**MASTERY, "where": r"^(Skill|Construct|Sneak) Mastery$", "cols": r"Level|Rank|Bonus|^$"},
]

#: Rules by the template whose calls are the table's rows.
TEMPLATE_RULES: dict[str, dict[str, Any]] = {
    "Detdrops": J(1, "enemies that drop the item", repo="DetDropsRepo"),
    "Dialogue/row": J(1, "NPC dialogue", repo="NpcRepo"),
    "Skilling/row": J(1, "skilling resource nodes", needs="skilling resource nodes"),
    "DungeonEnemy": J(1, "dungeon enemies", repo="DungeonEnemyRepo"),
    "Cardset": J(1, "card set bonuses", repo="CardSetRepo"),
    "Traps/row": J(1, "trap boxes", repo="TrapBoxRepo"),
    "Skillingbonus": J(2, "a skill's bonuses from every system, kept in Template:Skillingbonus"),
    "Colosseumwave/row": J(1, "colosseum waves", needs="colosseum waves"),
    "Colosseumwave/row2": J(1, "colosseum waves", needs="colosseum waves"),
    "Killcap/row": J(1, "AFK kill caps", needs="kill caps"),
    "Minehead/row": J(1, "Minehead opponents", needs="Minehead opponents"),
    "SummoningBattle/Row": J(1, "summoning stone battles", needs="summoning battles"),
    "Tasks/row": J(1, "tasks", repo="TaskDescriptionRepo"),
    "Meritshop/row": J(1, "merit shop", repo="TaskShopDescRepo"),
    "Taskunlocks/row": J(1, "task unlocks", repo="TaskUnlocksRepo"),
    "PortalRequirementsTable/row": J(1, "portal requirements", repo="MapPortalsRepo"),
    "Orders/rowO": J(1, "post office orders", needs="post office orders"),
    "FarmingCrops/row": J(1, "crops", needs="crops"),
    "Constellations/row": J(1, "constellations", repo="ConstellationRepo"),
    "Shrine/row": J(1, "worship totems", repo="WorshipRepo"),
    "UI/row": J(1, "weekly battle shop", repo="WeeklyShopRepo"),
    "Quest/row": J(1, "event quests", needs="event quests"),
    "Sailing/Islandrow": J(1, "sailing islands", repo="IslandInfoRepo"),
}

#: Rules by article.
OVERRIDES = {
    "3D Printer": [
        J(2, "printer sample-rate multipliers from every system", where=r"Sampling|Bonuses"),
    ],
    "Alchemy": [
        J(1, "Liquid Shop stock", repo="BubbleRepo", where=r"^Liquid Shop$"),
        J(1, "Liquid Shop costs", needs=FORMULA, where=r"Costs$"),
        J(1, "cauldron brewing values", needs="cauldron brewing", where=r"^Brewing$"),
        J(1, "upgrade stone success chances", needs="upgrade stones", where=r"UPG Stone"),
        J(1, "level-up gift rewards", needs="Alchemy level-up gifts", where=r"Level up Gift", index=15),
    ],
    "Alchemy/High-IQ Cauldron": [J(4, "cost calculator", index=0)],
    "Alchemy/Kazam Cauldron": [J(4, "cost calculator", index=0)],
    "Alchemy/Power Cauldron": [J(4, "cost calculator", index=0)],
    "Alchemy/Quicc Cauldron": [J(4, "cost calculator", index=0)],
    "Alchemy/Vials": [J(1, "vial level costs", needs="vial levels", where=r"Vial Upgrades")],
    "Arcade": [
        J(1, "arcade bucket rewards", repo="ArcadeRewardRepo", where=r"Bucket Rewards|Rare Reward"),
        J(1, "arcade bonus costs", needs=FORMULA, where=r"Bonus Cost"),
    ],
    "Arcane Cultist": [J(1, "arcane crystal bonus by kills", needs=FORMULA, index=0)],
    "Atom Collider": [J(2, "talents the Helium atom works with", index=1)],
    "Automation Arm": [
        J(1, "automation arm upgrades", needs="automation arm", index=0),
        J(1, "Miniature Soul Apparatus bonuses", needs="MSA bonuses", where=r"MSA"),
    ],
    "Bosses": [J(4, "boss summaries")],
    "Bosses/en": [J(4, "boss summaries")],
    "Bosses/fr": [J(4, "boss summaries")],
    "Journeyman": [J(1, "birthday drop table", needs="gift drop tables")],
    "Skills": [J(4, "skill summaries")],
    "Trapping": [J(1, "pen pals minigame", needs="minigames", where=r"Pen Pals")],
    "Bonus Ballot": [J(1, "ballot bonuses", needs="ballot bonuses")],
    "Breeding": [
        J(1, "egg rarities", needs="egg rarities", where=r"Egg Rarity"),
        J(1, "breedability thresholds", needs="breedability", where=r"Breedability"),
        J(1, "shiny levels", needs=FORMULA, where=r"Shiny Mobs"),
        J(1, "territories and spices", repo="TerritoryFightRepo", where=r"Territories"),
        J(1, "pet arena waves", needs="pet arena waves", where=r"^Pet Arena$"),
        J(1, "arena bonuses", repo="ArenaBonusRepo", where=r"Arena Bonuses"),
    ],
    "Bubba the Chonky Seal's Arctic Market of Meats": [
        J(1, "Bubba gifts", needs="Bubba gifts", where=r"Gifts"),
        J(1, "Bubba bonuses", needs="Bubba bonuses", where=r"Bonuses from"),
        J(1, "megaflesh", repo="BubbaUpgradeRepo", where=r"Megaflesh"),
    ],
    "Catching": [J(1, "catching nodes", needs="skilling resource nodes", where=r"Bugs")],
    "Character Creation": [
        J(1, "starting hats", repo="ItemRepo", where=r"Starting Hats"),
        J(1, "character slot unlocks", needs="character slot unlocks", where=r"Slot Unlocks"),
    ],
    "Choppin": [J(1, "trees", needs="skilling resource nodes", where=r"Trees")],
    "Classes": [
        J(1, "family bonuses", needs="family bonuses", where=r"Family Bonuses"),
        J(1, "class paths", repo="GameClassRepo", where=r"Class Paths|Datamined"),
        J(4, "class descriptions laid out by stage", where=r".*"),
    ],
    "Codex": [J(1, "family bonuses", needs="family bonuses")],
    "Coins": [
        J(2, "money bonuses from every system", index=0),
        J(1, "drop-rate multiplier", needs=FORMULA, index=1),
    ],
    "Colosseum": [J(4, "colosseum banner")],
    "Colosseum/Astro": [J(4, "colosseum banner", index=0), J(1, "point thresholds", repo="ColosseumRepo", where=r"Point")],
    "Colosseum/Chillsnap": [J(4, "colosseum banner", index=0), J(1, "point thresholds", repo="ColosseumRepo", where=r"Point")],
    "Colosseum/Dewdrop": [J(4, "colosseum banner", index=0), J(1, "point thresholds", repo="ColosseumRepo", where=r"Point")],
    "Colosseum/Molten": [J(4, "colosseum banner", index=0), J(1, "point thresholds", repo="ColosseumRepo", where=r"Point")],
    "Colosseum/Sandstone": [J(4, "colosseum banner", index=0), J(1, "point thresholds", repo="ColosseumRepo", where=r"Point")],
    "Colosseum/Whimsical": [J(4, "colosseum banner", index=0), J(1, "point thresholds", repo="ColosseumRepo", where=r"Point")],
    "Construction": [
        J(1, "refinery power ranks", needs=FORMULA, where=r"Powering up"),
        J(1, "cogs", needs="cogs", where=r"Cogs"),
        J(1, "flag requirements", needs="flags", where=r"Flags"),
        J(2, "construction slot sources from every system", where=r"Trimmed"),
    ],
    "Cooking": [
        J(1, "kitchen table upgrades", needs="kitchen upgrades", where=r"Table Upgrades"),
        J(1, "meal levelling costs", needs=FORMULA, where=r"Leveling Meals"),
        J(1, "ribbon ranks", needs="ribbons", where=r"Ribbons"),
        J(1, "recipe unlocks by spice", needs="recipe unlocks (W13)", where=r"Unlocking Recipes"),
    ],
    "Guild Giftbox": [J(1, "guild giftbox rolls", needs="guild giftboxes", where=r".*")],
    "Coral Kid": [J(1, "Coral Kid upgrades", needs="Coral Kid upgrades")],
    "Coral Reef": [
        J(1, "reef fish", needs="coral reef fish", where=r"^Fish$"),
        J(1, "corals", repo="CoralReefUpgradeRepo", index=1),
        J(1, "reef level unlocks", needs="coral reef levels", where=r"^Corals$"),
        J(2, "coral bonuses from every system", where=r"Bonuses"),
    ],
    "Crystal Monster": [J(2, "crystal monster sources from every system")],
    "Dancing Coral": [J(1, "Dancing Coral upgrades", needs="Dancing Coral upgrades", index=0)],
    "Divinity": [
        J(4, "divine summoning images", where=r"The Process"),
        J(1, "sacrifice costs", needs=FORMULA, where=r"Sacrifice"),
        J(1, "divines", repo="GodInfoRepo", where=r"The Divines"),
        J(2, "Kattlekruk bubble sources", where=r"Kattlekruk"),
    ],
    "Drop Rate": [J(2, "drop-rate sources from every system", where=r".*")],
    "Dungeons": [
        J(1, "party drop-rate multiplier", needs=FORMULA, where=r"Party Chance"),
        J(1, "dungeon traits", repo="DungeonTraitRepo", where=r"^Traits$"),
        J(1, "dungeon passive stats", repo="DungeonPassiveRepo", where=r"Passive Stats|Non-Dungeon"),
        J(1, "dungeon shop", repo="FlurboShopRepo", where=r"Star Talents|Pendants"),
        J(1, "equipment enhancers", repo="DungeonEnhancementRepo", where=r"Enhancers"),
        J(1, "dungeon rank icons", needs="dungeon ranks", where=r"^Icons$"),
    ],
    "Dungeons/Crypt of Snakenhotep": [
        J(1, "dungeon rooms", needs="dungeon rooms", where=r"Rooms"),
        J(1, "boss dialogue", needs="boss dialogue", cols=r"Dialogue"),
    ],
    "Dungeons/Glacial Basement": [J(1, "dungeon jobs", needs="dungeon jobs", where=r"Jobs")],
    "Dungeons/Grandfrog's Gazebo": [
        J(1, "gazebo summoning", needs="dungeon summoning", where=r"Summoning Info"),
        J(1, "boss dialogue", needs="boss dialogue", cols=r"Dialogue"),
    ],
    "Elemental Sorcerer": [J(1, "talent points by level", needs=FORMULA)],
    "Emperor": [J(1, "boss dialogue", needs="boss dialogue", where=r"Drops")],
    "Equinox": [
        J(1, "dream challenges", repo="DreamChallengeRepo", where=r"Dream Clouds|Nightmares"),
        J(1, "equinox bar requirements", needs="equinox bar", where=r"Equinox Bar"),
    ],
    "Experience pearls": [J(1, "pearls", repo="ItemRepo")],
    "Farming": [
        J(1, "seeds", repo="SeedInfoRepo", where=r"List of Seeds"),
        J(1, "land ranks", needs="land ranks", where=r"Land Rank"),
        J(1, "stickers", needs="stickers", where=r"Sticker"),
    ],
    "Fishing": [J(1, "fish", repo="FishPoolRepo", where=r"Efficiency")],
    "Forging": [
        J(1, "forge upgrades", needs="forge upgrades", index=0),
        J(1, "oils", repo="ItemRepo", where=r"^Oil$"),
    ],
    "Forlorn Grandfrogger": [J(1, "boss summoning costs", needs="dungeon summoning")],
    "Grandfrogger": [J(1, "boss summoning costs", needs="dungeon summoning")],
    "Rotting Grandfrogger": [J(1, "boss summoning costs", needs="dungeon summoning")],
    "Vengeful Grandfrogger": [J(1, "boss summoning costs", needs="dungeon summoning")],
    "Game Mechanics Stats": [J(4, "stat explanations")],
    "Gaming": [
        J(1, "gaming plants", needs="gaming plants", where=r"Mutation"),
        J(1, "gaming imports", needs="gaming imports", index=1),
        J(1, "import ranks", needs=FORMULA, index=2),
        J(1, "guess chances", needs=FORMULA, index=3),
        J(4, "prose", index=4),
        J(1, "snail log", needs="gaming snail", index=5),
        J(1, "palette messages", needs="palette messages", index=12),
    ],
    "Gem Shop": [
        J(2, "real-money packs and prices", where=r"Packs$", cols=r"Package Name"),
        J(1, "card pack odds", needs="card pack odds", where=r"Card Packs"),
        J(4, "note", cols=r"Package Name"),
        J(4, "layout", index=9),
        J(1, "gem shop items", repo="GemShopRepo", where=r"Quality Obol Stack"),
    ],
    "Gem Shop/Limited Specials": [J(2, "limited specials by date", where=r".*")],
    "Giant Monsters": [
        J(1, "giant spawn chances", needs=FORMULA, where=r"Spawn Chances"),
        J(2, "giant-monster modifiers from every system", where=r".*"),
    ],
    "Glimbo's Swap Meet": [J(2, "Glimbo bonus sources", where=r"Glimbo Bonuses")],
    "Gold Pocketwatch/Applications": [J(2, "what the pocketwatch resets")],
    "Guilds": [J(1, "guild giftboxes", needs="guild giftboxes", where=r"Giftboxes")],
    "Island Expeditions": [J(1, "island expeditions", needs="island expeditions", where=r".*")],
    "Keychains": [J(1, "keychains", repo="KeychainBonusRepo")],
    "Killroy's Slaughterhouse": [
        J(1, "skull shop", repo="SkullShopRepo", where=r"Skull Shop"),
        J(1, "room upgrades", needs="Killroy room upgrades", where=r"Room Upgrades"),
        J(1, "Killroy Prime", needs=FORMULA, where=r"Killroy Prime", index=3),
    ],
    "Masterius": [J(1, "Masterius tasks", needs="Masterius tasks")],
    "Massive Troll": [J(1, "boss dialogue", needs="boss dialogue")],
    "Minigames": [J(1, "minigame rules and bonuses", needs="minigames")],
    "Multi Meritocracy": [J(1, "meritocracy bonuses", needs="meritocracy bonuses")],
    "Obols": [J(1, "obol rules", needs="obol rules")],
    "Orion the Great Horned Owl's Feather Enterprise": [
        J(1, "Orion bonuses", needs="Orion bonuses", where=r"Bonuses of"),
        J(1, "megafeathers", needs="megafeathers", where=r"Megafeathers"),
    ],
    "Pets": [J(1, "pet food tiers", needs="pet food")],
    "Poppy the Kangaroo Mouse's Fish Pond": [
        J(1, "Poppy bonuses", needs="Poppy bonuses", where=r"Bonuses from"),
        J(1, "megafish", needs="megafish", where=r"Megafish"),
    ],
    "Post Office": [J(1, "streak bonuses", needs="post office streaks", where=r"^Orders$")],
    "Quests/dialogue": [J(1, "quest dialogue", repo="QuestNameRepo")],
    "Random Events": [J(1, "random events", needs="random events")],
    "Research": [
        J(1, "posty notes", needs="posty notes", where=r"Posty"),
        J(1, "research shapes", needs="research shapes", where=r"Shapes"),
    ],
    "Sailing": [
        J(1, "slot unlock costs", needs=FORMULA, where=r"Slot Unlock"),
        J(1, "captains", repo="CaptainBonusRepo", where=r"Captains"),
        J(1, "ship tiers", needs="ship tiers", where=r"Ships"),
        J(1, "chests", needs="sailing chests", where=r"Chests"),
    ],
    "Secrets": [J(1, "chat commands", needs="chat commands", where=r"Misc Secrets")],
    "Smithing": [
        J(4, "navigation", where=r"Crafting"),
        J(1, "anvil points", needs="anvil points", where=r"Anvil Points"),
        J(4, "navigation", index=9),
    ],
    "Sneaking": [
        J(1, "untying", needs="sneaking untie floors", where=r"Untying"),
        J(1, "sneaking floors", needs="sneaking floors", where=r"^Floors$"),
    ],
    "Stamps": [J(4, "stub", where=r"Bribes")],
    "Storage": [J(1, "storage chests", repo="ItemRepo")],
    "Talent Book Library": [
        J(1, "VIP bookshelf", needs="VIP library", cols=r"VIP Membership"),
        J(2, "VIP membership sources from every system", where=r".*"),
    ],
    "Tasks": [J(4, "navigation")],
    "Tasks/Unlocks": [J(1, "task unlock requirements", repo="TaskUnlocksRepo")],
    "The Button": [J(1, "button presses", repo="ButtonTaskRepo")],
    "The Clamworks": [
        J(2, "active-play effects", where=r"Active play"),
        J(1, "clamworks upgrades", needs="clamworks", where=r"Upgrades|Bonuses"),
    ],
    "The Gallery": [J(1, "gallery trophies and nametags", needs="gallery")],
    "The Rift": [
        J(1, "rift challenges", repo="RiftMonsterRepo", where=r"Rift Challenges"),
        J(1, "rift bonuses", repo="RiftBonusRepo", where=r"Rift Bonuses", index=1),
        J(1, "sneak mastery", needs="skill mastery bonuses (The Rift)", where=r"Rift Bonuses", index=2),
    ],
    "The Tome": [
        J(1, "tome bonuses", needs="tome bonuses", where=r"Tome Bonuses"),
        J(2, "leaderboard thresholds by date", where=r"Leaderboard"),
    ],
    "Twitch Prizes": [J(2, "Twitch prizes")],
    "Upgrade Vault": [
        J(4, "colour legend", index=0),
        J(1, "bonus by level", needs=FORMULA, index=2),
    ],
    "Weekly Battles": [
        J(1, "weekly bosses", repo="WeeklyBossRepo", where=r"Weekly Bosses"),
        J(1, "weekly tasks", repo="WeeklyTaskRepo", where=r"^Tasks$"),
        J(1, "weekly actions", repo="WeeklyActionRepo", where=r"Actions"),
        J(1, "weekly shop", repo="WeeklyShopRepo", where=r"Shop Rewards"),
    ],
    "Wind Walker": [J(1, "abominations", repo="TitanRepo", where=r"Abominations")],
    "World Crystals": [J(1, "world crystals", repo="ItemRepo")],
    # Worldtable/row stores an AreaData row only when given a fourth argument;
    # its rows are the stations and NPCs of each area.
    "Worlds": [J(1, "area features", needs="area features (stations and NPCs per area)",
                 where=r".*")],
    "Worship": [
        J(1, "worship enemies", needs="worship enemy traits", where=r"Enemy (Rank|Size|Color)"),
        J(2, "class advice", where=r"Class Usefulness"),
    ],
}

#: Families of pages judged together.
PREFIX_RULES: list[tuple[str, list[dict[str, Any]]]] = [
    ("Events/", [
        J(2, "dig locations by date", cols=r"Date"),
        J(1, "event data", needs="events (W3)"),
    ]),
    ("The Caverns/", [
        J(1, "cavern data", needs="caverns (W2)"),
    ]),
]


def _hits(rule: dict[str, Any], t: Table, index: int) -> bool:
    if "index" in rule and rule["index"] != index:
        return False
    if "where" in rule and not re.search(rule["where"], t.heading or t.caption or "", re.I):
        return False
    if "cols" in rule and not re.search(rule["cols"], "; ".join(t.columns), re.I):
        return False
    return True


def rule_for(article: str, t: Table, index: int) -> tuple[dict[str, Any] | None, bool]:
    """The first rule that matches the table, and whether it names the table
    (a heading, columns or position) rather than every table on the page."""
    rules = list(GLOBAL_RULES) + list(OVERRIDES.get(article, []))
    for prefix, more in PREFIX_RULES:
        if article.startswith(prefix):
            rules += more
    if article.endswith(" Card Pack"):
        rules.insert(0, J(1, "card pack odds", repo="CardPackRepo", where=r".*"))
    for rule in rules:
        if _hits(rule, t, index):
            specific = any(k in rule for k in ("index", "where", "cols"))
            return rule, specific
    return None, False


QUERY_MARK = re.compile(r"#cargo_query|#invoke|#dpl|#ask|cargo_compound")


def row_texts(t: Table, column: int) -> list[str]:
    out = []
    for row in t.rows:
        cols = row_columns(row)
        out.append(clean(cols[column], keep_files=True) if column < len(cols) else "")
    return out


def classify(article: str, index: int, t: Table, facts: dict[str, dict[str, Any]],
             idx: dict[str, list[tuple[str, int]]], game: dict[str, GameRepo],
             cargo: dict[str, Any]) -> dict[str, Any]:
    """One table's record: where it is, what it holds, and its kind."""
    templates = Counter(r.template for r in t.rows if r.template)
    typed = sum(1 for r in t.rows if not r.template)
    rec: dict[str, Any] = {
        "article": article,
        "index": index,
        "line": t.line,
        "heading": t.heading,
        "caption": t.caption,
        "columns": t.columns,
        "rows": len(t.rows),
        "rows_typed": typed,
        "rows_by_template": dict(templates),
        "opened_by": t.opened_by,
        "inside_template": t.nested_in,
        "class": t.attrs,
        "kind": None,
        "reason": "",
        "subject": t.heading or t.caption or "",
        "repository": None,
        "store": None,
        "match": None,
    }
    m = match_table(t, idx, game) if t.rows else None
    if m:
        rec["match"] = {
            "repository": m["repo"],
            "column": m["column"],
            "rows_named": len(m["rows_named"]),
            "game_rows": m["game_rows"],
            "reference": m["reference"],
        }
    rule, specific = rule_for(article, t, index)
    stores = sorted({s for n in templates for s in facts.get(n, {}).get("stores", [])})
    if stores:
        rec["store"] = {
            "templates": sorted(n for n in templates if facts.get(n, {}).get("stores")),
            "tables": stores,
            "table_rows": {s: cargo["tables"].get(s, {}).get("rows") for s in stores},
            "table_pages": {s: cargo["tables"].get(s, {}).get("pages") for s in stores},
            "queried_by": {s: cargo["tables"].get(s, {}).get("queried_by", {}) for s in stores},
        }
    raw_rows = [" ".join(r.cells + r.headers + r.args) for r in t.rows]
    main_template = templates.most_common(1)[0][0] if templates else None

    def judged(r: dict[str, Any], why: str) -> None:
        rec.update(kind=r["kind"], reason=why, subject=r["subject"])
        if r["kind"] == 1:
            rec["repository"] = r.get("repo")
            rec["needs"] = r.get("needs")

    if templates and all(PATCHNOTE.match(n) for n in templates):
        rec.update(kind=4, reason="patch notes", subject="patch notes")
    elif article.startswith("Changelog"):
        rec.update(kind=4, reason="patch notes", subject="patch notes")
    elif raw_rows and all(QUERY_MARK.search(x) for x in raw_rows):
        rec.update(kind=3, reason="rows drawn by a query or module")
    elif rule and specific:
        judged(rule, "judged: heading, columns or position")
    elif not t.rows:
        rec.update(kind=4, reason="no data rows")
    elif stores:
        rec.update(kind=3, reason="rows are calls to a store template")
    elif main_template in TEMPLATE_RULES:
        judged(TEMPLATE_RULES[main_template], f"judged: rows are {{{{{main_template}}}}} calls")
    elif ("wikitable" not in t.attrs and t.opened_by == "{|" and not t.nested_in
          and not (m and len(m["rows_named"]) >= 3)):
        rec.update(kind=4, reason="layout table (no wikitable class)")
    elif m and not m["reference"]:
        rec.update(kind=1, reason="a column names the repository's rows",
                   repository=m["repo"])
    elif rule:
        judged(rule, "judged: every other table on the page")
    elif len(t.rows) == 1 and len(raw_rows[0]) < 40:
        rec.update(kind=4, reason="one short row")
    elif m:
        rec.update(kind=None, reason=f"names {m['repo']} rows in passing; subject not held")
    else:
        rec.update(kind=None, reason="no repository names a column of its rows")
    return rec


def gap_check(name: str, tokens: list[str], text: str,
              exclude: frozenset[str] = frozenset()) -> dict[str, Any]:
    """Whether a game name is on the page: exactly, spelt otherwise (the
    closest phrase of about its length at or above FUZZY that is not another
    row's name), or absent."""
    if f" {name} " in text:
        return {"found": "exact"}
    ratio, where = similar(name, tokens, exclude)
    return {"found": "spelt" if ratio >= FUZZY else "absent",
            "closest": where, "similarity": round(ratio, 3)}


def pair_rows(rec: dict[str, Any], t: Table, game: dict[str, GameRepo]) -> None:
    """For a kind-1 table with a repository: which game rows it holds, which of
    its rows the game spells otherwise, and which the game does not have.

    By name where the repository names its rows and a column of the table
    carries them; by the words of the row's text otherwise.
    """
    repo = game.get(rec["repository"] or "")
    if rec["kind"] != 1 or repo is None:
        return
    m = rec["match"]
    if m and m["repository"] == repo.name:
        column = m["column"]
        names = [(n, i) for i, row in enumerate(repo.rows) for n in row]
        all_names = frozenset(n for n, _ in names)
        held: set[int] = set(m["game_rows"])
        extra, spelt = [], []
        for r_i, text in enumerate(row_texts(t, column)):
            k = " " + norm(text) + " "
            hit = [i for n, i in names if f" {n} " in k]
            if hit:
                continue
            toks = norm(text).split()
            best, who = 0.0, -1
            for n, i in names:
                if toks:
                    ratio, _ = similar(n, toks, all_names - {n})
                    if ratio > best:
                        best, who = ratio, i
            if best >= FUZZY:
                held.add(who)
                spelt.append({"wiki": text[:80], "game": repo.labels[who],
                              "similarity": round(best, 3)})
            elif text.strip():
                extra.append(text[:80])
        rec.update(method="names", game_rows_held=sorted(held),
                   rows_spelt_otherwise=spelt, rows_not_in_game=extra)
    else:
        got_t, got_g = by_words(t, repo)
        if not got_g:
            rec.update(method="unpaired", game_rows_held=None, rows_spelt_otherwise=[],
                       rows_not_in_game=[])
            rec["repository_rows"] = len(repo.rows)
            return
        extra = [clean(" ".join(row_columns(r)))[:80] for i, r in enumerate(t.rows)
                 if i not in got_t]
        rec.update(method="words", game_rows_held=sorted(got_g),
                   rows_spelt_otherwise=[], rows_not_in_game=extra)
    rec["repository_rows"] = len(repo.rows)


def repo_coverage(records: list[dict[str, Any]], articles: dict[str, Any],
                  game: dict[str, GameRepo]) -> dict[str, Any]:
    """Per repository held by kind-1 tables: the articles holding it, the game
    rows those tables hold, and the game rows missing from every one of those
    articles.

    Gaps are claimed only for groups of the repository whose rows the tables
    hold at least half of. A named row is checked against the whole text of
    every article with a kind-1 table of the repository: found exactly (named
    outside its table), spelt otherwise (FUZZY or better), present only inside
    a comment, or absent. A row without a name is paired by its words, which is
    weaker: such rows are reported as unpaired, not as absent.
    """
    held_by: dict[str, dict[str, set[int]]] = defaultdict(lambda: defaultdict(set))
    every: dict[str, set[str]] = defaultdict(set)
    method: dict[str, str] = {}
    for rec in records:
        if rec["kind"] == 1 and rec.get("repository") in game:
            every[rec["repository"]].add(rec["article"])
        if rec.get("game_rows_held") is not None and rec.get("method") != "unpaired":
            held_by[rec["repository"]][rec["article"]].update(rec["game_rows_held"])
            method[rec["repository"]] = rec["method"]
    out: dict[str, Any] = {}
    for repo_name, arts in sorted(held_by.items()):
        repo = game[repo_name]
        held = set().union(*arts.values())
        coverage = len(held) / len(repo.rows)
        entry: dict[str, Any] = {
            "game_rows": len(repo.rows),
            "articles": {a: len(v) for a, v in sorted(arts.items(), key=lambda x: -len(x[1]))},
            "articles_checked": sorted(every[repo_name]),
            "held_in_tables": len(held),
            "coverage": round(coverage, 3),
            "method": method[repo_name],
        }
        group_size = Counter(repo.groups)
        group_held = Counter(repo.groups[i] for i in held)
        claimable = {g for g in group_size if group_held[g] / group_size[g] >= 0.5}
        entry["groups"] = ({g or "(all)": f"{group_held[g]}/{group_size[g]}" for g in group_size}
                           if len(group_size) > 1 else None)
        if not claimable:
            entry.update(absent=None,
                         note="the tables hold under half of every group; gaps not claimed")
            out[repo_name] = entry
            continue
        all_names = frozenset(n for row in repo.rows for n in row)
        raw = {a: articles[a]["text"] for a in every[repo_name]}
        joined = " " + " ".join(norm(clean(strip_comments(x), keep_files=True))
                                for x in raw.values()) + " "
        with_comments = " " + " ".join(norm(x) for x in raw.values()) + " "
        tokens = joined.split()
        lines = [words_of(clean(line, keep_files=True))
                 for x in raw.values() for line in strip_comments(x).split("\n")]
        absent, spelt, outside, commented, unpaired = [], [], [], [], []
        for i in range(len(repo.rows)):
            if i in held or repo.groups[i] not in claimable:
                continue
            if repo.rows[i]:
                name = repo.rows[i][0]
                c = gap_check(name, tokens, joined, all_names - set(repo.rows[i]))
                if c["found"] == "exact":
                    outside.append(repo.labels[i])
                elif c["found"] == "spelt":
                    spelt.append({"game": repo.labels[i], "wiki": c["closest"],
                                  "similarity": c["similarity"]})
                elif f" {name} " in with_comments:
                    commented.append(repo.labels[i])
                else:
                    absent.append({"game": repo.labels[i], "closest": c["closest"],
                                   "similarity": c["similarity"]})
            else:
                gw = repo.words[i]
                best = max((len(gw & lw) / len(gw) for lw in lines if lw), default=0.0) \
                    if gw else 0.0
                if best >= 0.6:
                    outside.append(repo.labels[i])
                else:
                    unpaired.append(repo.labels[i])
        entry.update(outside_tables=outside, spelt_otherwise=spelt, absent=absent,
                     in_comments_only=commented, unpaired_by_words=unpaired)
        out[repo_name] = entry
    return out


# ----------------------------------------------------------------------------
# Families and readers
# ----------------------------------------------------------------------------

#: Articles grouped into the subject families part 2 converts together, by
#: world where the game groups them so, and by subject otherwise.
FAMILIES: list[tuple[str, str]] = [
    (r"^Changelog", "Changelog (patch notes)"),
    (r"^Events(/|$)", "Events (W3)"),
    (r"^The Caverns(/|$)", "The Caverns (done in W2)"),
    (r"^Sailing$", "Sailing (done in W2)"),
    (r"^Tasks(/|$)", "Tasks and merit shops"),
    (r"Achievements$", "Achievements"),
    (r"^Alchemy(/|$)", "Alchemy"),
    (r"^Post Office", "Post Office"),
    (r"^Colosseum(/|$)", "Colosseum"),
    (r"^Dungeons(/|$)|^RNG Items|Grandfrogger$|^Keychains$", "Dungeons"),
    (r"^Gem Shop", "Gem Shop"),
    (r"^(Mining|Choppin|Fishing|Catching|Smithing|Forging)$", "World 1-2 skills"),
    (r"^(Construction|Worship|Trapping|Salt Lick|Atom Collider|3D Printer|Automation Arm)$"
     r"|Traps$|^Containment of the Zrgyios$", "World 3 skills"),
    (r"^(Cooking|Breeding|Laboratory|The Rift)$", "World 4 skills"),
    (r"^(Divinity|Gaming)$", "World 5 skills"),
    (r"^(Farming|Farming/Market|Sneaking|Summoning)$", "World 6 skills"),
    (r"^(Spelunking|Research|The Button|Mr Minehead's Depth Charge|Coral Reef|Coral Kid|"
     r"Dancing Coral|Legend Talents|Zenith Market|The Clamworks|The Gallery|"
     r"Bubba the Chonky Seal's Arctic Market of Meats|"
     r"Orion the Great Horned Owl's Feather Enterprise|"
     r"Poppy the Kangaroo Mouse's Fish Pond)$", "World 7 systems"),
    (r"^(Wind Walker|Arcane Cultist|Death Bringer|Elemental Sorcerer|Classes|Codex|"
     r"Journeyman|Masterius)$", "Classes and class systems"),
    (r"^(Star Signs|Character Creation)$", "Star signs"),
    (r"^(Emperor|Massive Troll|Kattlekruk|King Doot|Architect Toucan|Mobile Phone|"
     r"Quests/dialogue|Bosses.*)$", "Boss and NPC dialogue"),
    (r"^(Drop Rate|Coins|Crystal Monster|Giant Monsters|Talent Book Library|"
     r"Gold Pocketwatch/Applications)$", "Stat sources across systems"),
    (r"^(Upgrade Vault|Glimbo's Swap Meet|Equinox|Arcade|Bonus Ballot|Multi Meritocracy|"
     r"Killroy's Slaughterhouse|Weekly Battles|Guilds|Guild Bonuses|Island Expeditions|"
     r"The Tome)$", "Account upgrades and minigame shops"),
    (r"^(Obols|Cards|Set Bonuses|Storage|World Crystals|Experience pearls|Vendors|Pets|"
     r"Quest Items|Tokens|Tools|Weapons|Stamps)$", "Items, cards and obols"),
    (r"^(Portal Requirements|Random Events|Minigames|Game Mechanics.*|Secrets|"
     r"Twitch Prizes|Worlds|Skills|Bestiary/Table)$", "Maps and mechanics"),
]


def family_of(article: str, recs: list[dict[str, Any]]) -> str:
    for pattern, name in FAMILIES:
        if re.search(pattern, article):
            return name
    stores = {s for r in recs if r["store"] for s in r["store"]["tables"]}
    if any("Detdrops" in r["rows_by_template"] for r in recs):
        return "Item pages: enemies that drop them"
    if stores & {"NormalDropTables", "RareDropTables"}:
        return "Drop tables on enemy pages"
    if stores:
        return "Store rows on single pages"
    return "Other pages"


def readers(w: Wiki, titles: list[str], refresh: bool) -> dict[str, dict[str, int]]:
    """Per article: main-namespace pages linking to it, and pages transcluding it."""
    path = CACHE / "readers.json"
    cached: dict[str, dict[str, int]] = {} if refresh or not path.is_file() else load_json(path)
    for title in titles:
        if title in cached:
            continue
        links = 0
        cont: dict[str, str] = {}
        while True:
            got = call(w, {"action": "query", "list": "backlinks", "bltitle": title,
                           "blnamespace": "0", "blfilterredir": "nonredirects",
                           "bllimit": "500", **cont})
            links += len(got["query"]["backlinks"])
            if "continue" not in got:
                break
            cont = {k: v for k, v in got["continue"].items() if k != "continue"}
        cached[title] = {"linked_from": links, "transcluded_in": len(embedded_in(w, title))}
    save_json(path, cached)
    return cached


# ----------------------------------------------------------------------------
# The run
# ----------------------------------------------------------------------------


def measure(version: str, sections: Path, refresh: bool) -> dict[str, Any]:
    w = Wiki(DEFAULT_API)
    articles = fetch_articles(w, refresh)
    templates = fetch_templates(w, articles, refresh)
    cargo = cargo_tables(w, refresh)
    facts = template_facts(templates)
    roles = template_roles(facts)
    game = game_index(version, sections)
    idx = name_lookup(game)
    pages = articles["pages"]

    records: list[dict[str, Any]] = []
    patch_notes: dict[str, dict[str, int]] = {}
    for title in sorted(pages):
        tables = parse_tables(html_tables_as_markup(strip_comments(pages[title]["text"])), roles)
        for i, t in enumerate(tables):
            rec = classify(title, i, t, facts, idx, game, cargo)
            if rec["reason"] == "patch notes":
                pn = patch_notes.setdefault(title, {"tables": 0, "rows": 0})
                pn["tables"] += 1
                pn["rows"] += rec["rows"]
                continue
            pair_rows(rec, t, game)
            rec["scope"] = scope_of(title)
            records.append(rec)

    coverage = repo_coverage(records, pages, game)
    by_article: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for rec in records:
        by_article[rec["article"]].append(rec)
    needs_readers = sorted(a for a, recs in by_article.items()
                           if any(r["kind"] in (1, 2) for r in recs))
    read = readers(w, needs_readers, refresh)
    art_out: dict[str, Any] = {}
    for a, recs in by_article.items():
        fam = family_of(a, recs)
        for r in recs:
            r["family"] = fam
        p = pages[a]
        art_out[a] = {
            "family": fam,
            "scope": scope_of(a),
            "size": p["size"],
            "last_editor": p["user"],
            "last_edited": p["timestamp"][:10],
            "revid": p["revid"],
            "tables": len(recs),
            "tables_by_kind": dict(Counter(str(r["kind"]) for r in recs)),
            "rows": sum(r["rows"] for r in recs),
            "rows_by_kind": {str(k): sum(r["rows"] for r in recs if r["kind"] == k)
                             for k in sorted({r["kind"] for r in recs}, key=str)},
            "readers": read.get(a),
        }
    for a, pn in patch_notes.items():
        if a not in art_out:
            p = pages[a]
            art_out[a] = {"family": "Changelog (patch notes)", "scope": scope_of(a),
                          "size": p["size"], "last_editor": p["user"],
                          "last_edited": p["timestamp"][:10], "revid": p["revid"],
                          "tables": 0, "rows": 0, "readers": None}
        art_out[a]["patch_note_tables"] = pn["tables"]
        art_out[a]["patch_note_rows"] = pn["rows"]

    counts = headline(records, patch_notes, articles, art_out)
    return {
        "measured": articles["fetched_at"],
        "build": version,
        "counts": counts,
        "articles": art_out,
        "repositories": coverage,
        "cargo": {n: {k: v for k, v in c.items() if k != "fields"}
                  for n, c in cargo["tables"].items()},
        "tables": records,
    }


def headline(records: list[dict[str, Any]], patch_notes: dict[str, Any],
             articles: dict[str, Any], art_out: dict[str, Any]) -> dict[str, Any]:
    data = [r for r in records if r["kind"] in (1, 2, 3)]
    typed_tables = [r for r in records if r["opened_by"] == "{|" or r["rows_typed"]]
    return {
        "articles_listed": articles["listed"],
        "articles_read": len(articles["pages"]),
        "articles_with_a_table": len({r["article"] for r in records} | set(patch_notes)),
        "articles_with_patch_notes_only": len(set(patch_notes) - {r["article"] for r in records}),
        "articles_with_a_data_table": len({r["article"] for r in data}),
        "articles_with_kind_1_or_2": len({r["article"] for r in records if r["kind"] in (1, 2)}),
        "articles_with_kind_1_or_2_outside_w2_w3": len(
            {r["article"] for r in records if r["kind"] in (1, 2) and not r["scope"]}),
        "done_in_w2": {
            "articles": len({r["article"] for r in records if r["scope"] == DONE_IN_W2}),
            "tables": sum(1 for r in records if r["scope"] == DONE_IN_W2),
            "rows": sum(r["rows"] for r in records if r["scope"] == DONE_IN_W2),
            "kind_1_or_2_tables": sum(1 for r in records
                                      if r["scope"] == DONE_IN_W2 and r["kind"] in (1, 2)),
            "kind_1_or_2_rows": sum(r["rows"] for r in records
                                    if r["scope"] == DONE_IN_W2 and r["kind"] in (1, 2)),
        },
        "tables": len(records),
        "patch_note_tables": sum(p["tables"] for p in patch_notes.values()),
        "patch_note_rows": sum(p["rows"] for p in patch_notes.values()),
        "tables_by_kind": {str(k): sum(1 for r in records if r["kind"] == k)
                           for k in (1, 2, 3, 4, None)},
        "rows_by_kind": {str(k): sum(r["rows"] for r in records if r["kind"] == k)
                         for k in (1, 2, 3, 4, None)},
        "typed_rows_by_kind": {str(k): sum(r["rows_typed"] for r in records if r["kind"] == k)
                               for k in (1, 2, 3, 4, None)},
        "template_rows_by_kind": {str(k): sum(r["rows"] - r["rows_typed"] for r in records
                                              if r["kind"] == k) for k in (1, 2, 3, 4, None)},
        "kind_1_tables_with_repository": sum(1 for r in records
                                             if r["kind"] == 1 and r["repository"]),
        "kind_1_tables_needing_repository": sum(1 for r in records
                                                if r["kind"] == 1 and not r["repository"]),
        "kind_1_rows_with_repository": sum(r["rows"] for r in records
                                           if r["kind"] == 1 and r["repository"]),
        "kind_1_rows_needing_repository": sum(r["rows"] for r in records
                                              if r["kind"] == 1 and not r["repository"]),
        "unclassified_tables": sum(1 for r in records if r["kind"] is None),
        "wikitables_typed": sum(1 for r in records if r["opened_by"] == "{|"
                                and "wikitable" in r["class"]),
        "rows_in_typed_wikitables": sum(r["rows_typed"] for r in records
                                        if r["opened_by"] == "{|" and "wikitable" in r["class"]),
        "row_template_calls": sum(r["rows"] - r["rows_typed"] for r in records),
        "tables_typed_or_opened_on_page": len(typed_tables),
    }


# ----------------------------------------------------------------------------
# Writing
# ----------------------------------------------------------------------------

BRIEF = {  # the brief's figures, measured 2026-09-27 by another reading
    "articles": 4014, "articles_with_tables": 174, "wikitables": 543,
    "wikitable_rows": 6380, "row_template_calls": 4686,
}
START, END = "<!-- generated:start -->", "<!-- generated:end -->"


def compact(res: dict[str, Any]) -> dict[str, Any]:
    """The result as written to JSON: row indices become counts."""
    out = dict(res)
    tables = []
    for r in res["tables"]:
        r = dict(r)
        if r.get("match"):
            m = dict(r["match"])
            m["game_rows_named"] = len(m.pop("game_rows"))
            r["match"] = m
        held = r.pop("game_rows_held", None)
        r["game_rows_on_table"] = len(held) if held is not None else None
        tables.append(r)
    out["tables"] = tables
    return out


def md_escape(text: Any) -> str:
    return str(text).replace("|", "\\|").replace("\n", " ")


def family_numbers(res: dict[str, Any]) -> list[dict[str, Any]]:
    fams: dict[str, dict[str, Any]] = {}
    absent_by_article: Counter[str] = Counter()
    for repo, c in res["repositories"].items():
        if c.get("absent"):
            top = next(iter(c["articles"]))
            absent_by_article[top] += len(c["absent"])
    for a, art in res["articles"].items():
        f = fams.setdefault(art["family"], {
            "family": art["family"], "articles": 0, "size": 0, "linked_from": 0,
            "k1_repo": 0, "k1_needs": 0, "k2": 0, "k3": 0, "absent": 0, "tables_12": 0,
            "repos": set(), "needs": set(), "scope": set()})
        f["articles"] += 1
        f["size"] += art["size"]
        f["linked_from"] += (art.get("readers") or {}).get("linked_from", 0)
        f["absent"] += absent_by_article[a]
        if art.get("scope"):
            f["scope"].add(art["scope"])
    for r in res["tables"]:
        f = fams[r["family"]]
        if r["kind"] == 1 and r["repository"]:
            f["k1_repo"] += r["rows"]
            f["repos"].add(r["repository"])
        elif r["kind"] == 1:
            f["k1_needs"] += r["rows"]
            f["needs"].add(r.get("needs") or "")
        elif r["kind"] == 2:
            f["k2"] += r["rows"]
        elif r["kind"] == 3:
            f["k3"] += r["rows"]
        if r["kind"] in (1, 2):
            f["tables_12"] += 1
    return sorted(fams.values(), key=lambda f: -(f["k1_repo"] + f["k1_needs"] + f["k2"]))


def write_md(res: dict[str, Any], path: Path) -> None:
    c = res["counts"]
    L: list[str] = []
    add = L.append
    add(f"Measured {res['measured']} on the live wiki through `api.php`, against build "
        f"{res['build']}, by `.claude/scratch/w6_inventory.py`. Every main-namespace "
        "article that is not a redirect was read.")
    add("")
    add("## Counts")
    add("")
    add("| Measure | Count | Brief (2026-09-27) |")
    add("| --- | ---: | ---: |")
    add(f"| Main-namespace articles, not redirects | {c['articles_listed']:,} (all read) | {BRIEF['articles']:,} |")
    add(f"| Articles holding any table (patch notes included) | {c['articles_with_a_table']:,} | |")
    add(f"| … of which only patch notes | {c['articles_with_patch_notes_only']:,} | |")
    add(f"| Articles holding a table of kind 1, 2 or 3 | {c['articles_with_a_data_table']:,} | |")
    add(f"| Articles holding a table of kind 1 or 2 | {c['articles_with_kind_1_or_2']:,} | {BRIEF['articles_with_tables']:,} |")
    add(f"| … outside W2 and W3 | {c['articles_with_kind_1_or_2_outside_w2_w3']:,} | |")
    d = c["done_in_w2"]
    add(f"| Done in W2 (The Caverns and its subpages, Sailing): articles / tables / rows | "
        f"{d['articles']} / {d['tables']} / {d['rows']:,} | |")
    add(f"| … of which kind 1 or 2, still typed: tables / rows | "
        f"{d['kind_1_or_2_tables']} / {d['kind_1_or_2_rows']:,} | |")
    add(f"| Tables, patch notes excluded | {c['tables']:,} | |")
    add(f"| Typed wikitables (`{{\\|` with class `wikitable`) and their typed rows | {c['wikitables_typed']:,} / {c['rows_in_typed_wikitables']:,} | {BRIEF['wikitables']:,} / {BRIEF['wikitable_rows']:,} |")
    add(f"| Rows typed as row-template calls | {c['row_template_calls']:,} | {BRIEF['row_template_calls']:,} |")
    add(f"| Patch-note tables and rows (kind 4, counted apart) | {c['patch_note_tables']:,} / {c['patch_note_rows']:,} | |")
    add(f"| Unclassified tables | {c['unclassified_tables']} | |")
    add("")
    add("Differences from the brief follow from the definitions here: a table is "
        "any `{|` table, a table opened by a head template, a run of row-template "
        "calls, or a table inside a template argument; patch-note tables are "
        "counted apart; a row-template call with no arguments draws content kept "
        "in the template and is not a typed row; rows of per-entity stores "
        "(infoboxes, `NPCNote`, `QuestNote`, `ItemWrittenSourceStore`) are not "
        "table rows.")
    add("")
    add("## Kinds")
    add("")
    add("| Kind | Tables | Rows | Typed rows | Row-template rows |")
    add("| --- | ---: | ---: | ---: | ---: |")
    names = {"1": "1 the game holds it", "2": "2 the game does not", "3": "3 already data",
             "4": "4 not data"}
    for k in ("1", "2", "3", "4"):
        add(f"| {names[k]} | {c['tables_by_kind'][k]:,} | {c['rows_by_kind'][k]:,} | "
            f"{c['typed_rows_by_kind'][k]:,} | {c['template_rows_by_kind'][k]:,} |")
    add("")
    add(f"Kind 1 splits into **{c['kind_1_tables_with_repository']} tables, "
        f"{c['kind_1_rows_with_repository']:,} rows** whose repository the bot has, "
        f"and **{c['kind_1_tables_needing_repository']} tables, "
        f"{c['kind_1_rows_needing_repository']:,} rows** that need one first.")
    add("")
    add("Rules of classification, in order: patch notes and `Changelog/` pages are "
        "kind 4; a table whose every row is drawn by a query, module or DPL is kind 3; "
        "a judgement naming the table (heading, columns or position) decides it; a "
        "table with no data rows is kind 4; rows that call a Cargo store template are "
        "kind 3; rows that call a judged row template take that template's kind; a "
        "table without the `wikitable` class is layout unless a repository names three "
        "of its rows; a column naming the rows of a repository makes it kind 1; a "
        "judgement for every other table on the page decides the rest. Judgements are "
        "`OVERRIDES`, `TEMPLATE_RULES`, `GLOBAL_RULES` and `PREFIX_RULES` in the script.")
    add("")
    add("Kind-1 rows are paired with the repository's rows by name where a column "
        "carries the names (a spelling within 0.85 similarity counts, unless the "
        "phrase is another row's exact name), and by the words of the row otherwise "
        "(60% of the game row's words in one table row). Gaps are claimed only for "
        "groups of the repository whose rows the tables hold at least half of, and "
        "each claimed gap is checked against the whole text of every article holding "
        "the repository.")
    add("")

    fams = family_numbers(res)
    add("## Families")
    add("")
    add("Rows kept by hand per family, kinds 1 and 2; *absent* is game rows missing "
        "from the pages that hold the repository.")
    add("")
    add("| Family | Articles | Kind 1, repository held | Kind 1, needs one | Kind 2 | Kind 3 | Absent | Size (bytes) | Linked from | Scope |")
    add("| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |")
    for f in fams:
        add(f"| {f['family']} | {f['articles']} | {f['k1_repo']:,} | {f['k1_needs']:,} | "
            f"{f['k2']:,} | {f['k3']:,} | {f['absent']} | {f['size']:,} | {f['linked_from']:,} | "
            f"{', '.join(sorted(f['scope']))} |")
    add("")

    add("## Articles ranked by rows")
    add("")
    add("Every article holding a table of kind 1 or 2, by rows of kinds 1 to 3.")
    add("")
    add("| Rows | Tables | K1 | K2 | K3 | K4 | Article | Family | Size | Last edited | Editor | Linked from | Scope |")
    add("| ---: | ---: | ---: | ---: | ---: | ---: | --- | --- | ---: | --- | --- | ---: | --- |")
    arts = [(a, v) for a, v in res["articles"].items()
            if v.get("rows_by_kind", {}).get("1") or v.get("rows_by_kind", {}).get("2")]
    arts.sort(key=lambda x: -sum(x[1]["rows_by_kind"].get(k, 0) for k in ("1", "2", "3")))
    for a, v in arts:
        rk = v["rows_by_kind"]
        rows = sum(rk.get(k, 0) for k in ("1", "2", "3"))
        add(f"| {rows:,} | {v['tables']} | {rk.get('1', 0)} | {rk.get('2', 0)} | {rk.get('3', 0)} | "
            f"{rk.get('4', 0)} | {md_escape(a)} | {v['family']} | {v['size']:,} | {v['last_edited']} | "
            f"{md_escape(v['last_editor'])} | {(v.get('readers') or {}).get('linked_from', '')} | "
            f"{v['scope'] or ''} |")
    add("")

    add("## Repositories held by hand")
    add("")
    add("| Repository | Game rows | On tables | Coverage | Paired by | Absent | Only in a comment | Unpaired (words) | Spelt otherwise | Articles |")
    add("| --- | ---: | ---: | ---: | --- | ---: | ---: | ---: | ---: | --- |")
    for n, r in sorted(res["repositories"].items(), key=lambda x: -x[1]["held_in_tables"]):
        ab = r.get("absent")
        claimed = ab is not None
        add(f"| `{n}` | {r['game_rows']} | {r['held_in_tables']} | {r['coverage']:.0%} | "
            f"{r['method']} | {len(ab) if claimed else 'not claimed'} | "
            f"{len(r.get('in_comments_only') or []) if claimed else ''} | "
            f"{len(r.get('unpaired_by_words') or []) if claimed else ''} | "
            f"{len(r.get('spelt_otherwise') or [])} | "
            f"{md_escape(', '.join(f'{a} ({k})' for a, k in list(r['articles'].items())[:4]))} |")
    add("")
    add("### Absent from the page, per repository")
    add("")
    add("Game rows named nowhere in the text of the articles holding the repository, "
        "each with the closest phrase and its similarity. A similarity near 0.85 "
        "is usually an older name the page still carries.")
    add("")
    for n, r in sorted(res["repositories"].items()):
        if r.get("absent"):
            items = "; ".join(
                f"{md_escape(x['game'])}" + (f" (closest *{md_escape(x['closest'])}*, {x['similarity']})"
                                             if x.get("closest") else "")
                for x in r["absent"])
            add(f"- `{n}` ({len(r['absent'])}, by {r['method']}): {items}")
    add("")
    add("### Present only inside a comment")
    add("")
    for n, r in sorted(res["repositories"].items()):
        if r.get("in_comments_only"):
            add(f"- `{n}` ({len(r['in_comments_only'])}): "
                + "; ".join(md_escape(x) for x in r["in_comments_only"]))
    add("")
    add("### Unpaired by words (not confirmed as absent)")
    add("")
    for n, r in sorted(res["repositories"].items()):
        if r.get("unpaired_by_words"):
            add(f"- `{n}` ({len(r['unpaired_by_words'])}): "
                + "; ".join(md_escape(x[:60]) for x in r["unpaired_by_words"]))
    add("")
    add("### Spelt otherwise on the page")
    add("")
    for n, r in sorted(res["repositories"].items()):
        if r.get("spelt_otherwise"):
            add(f"- `{n}`: " + "; ".join(
                f"{md_escape(x['game'])} → *{md_escape(x['wiki'])}* ({x['similarity']})"
                for x in r["spelt_otherwise"]))
    add("")

    add("## Tables per article")
    add("")
    add("Kind 1 and 2 articles, every table. *Paired* is game rows found on the table; "
        "*not in game* is table rows whose subject names no row of the repository.")
    add("")
    by_article: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for r in res["tables"]:
        by_article[r["article"]].append(r)
    for a, v in arts:
        add(f"### {a}")
        add("")
        add(f"{v['size']:,} bytes; last edited {v['last_edited']} by {md_escape(v['last_editor'])}"
            + (f"; linked from {v['readers']['linked_from']} articles" if v.get("readers") else "")
            + (f"; in {v['scope']}'s scope" if v["scope"] else "") + ".")
        add("")
        add("| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |")
        add("| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |")
        for r in by_article[a]:
            repo = f"`{r['repository']}`" if r.get("repository") else md_escape(r.get("needs") or "")
            if r["kind"] == 3 and r.get("store"):
                repo = "store: " + ", ".join(r["store"]["tables"])
            calls = ", ".join(f"{n} {k}" for n, k in r["rows_by_template"].items())
            held = r.get("game_rows_held")
            add(f"| {r['index']} | {r['line']} | {md_escape(r['heading'] or r['caption'])[:50]} | "
                f"{r['kind']} | {md_escape(r['subject'])[:50]} | {repo} | {r['rows']} | "
                f"{r['rows_typed']} / {md_escape(calls) or 0} | "
                f"{len(held) if held is not None else ''} | "
                f"{len(r.get('rows_not_in_game') or []) if held is not None else ''} |")
        add("")

    add("## Kind 3: rows that are already data")
    add("")
    add("Every Cargo table that a row template on an article fills, whatever the "
        "table's kind (a kind-1 table can also store a row per call).")
    add("")
    add("| Cargo table | Rows stored | Pages storing | Row templates | Articles here | Queried by |")
    add("| --- | ---: | ---: | --- | ---: | --- |")
    stores: dict[str, dict[str, Any]] = {}
    for r in res["tables"]:
        if r.get("store"):
            for t in r["store"]["tables"]:
                s = stores.setdefault(t, {"templates": set(), "articles": set()})
                s["templates"].update(r["store"]["templates"])
                s["articles"].add(r["article"])
    for t, s in sorted(stores.items(), key=lambda x: -len(x[1]["articles"])):
        cg = res["cargo"].get(t, {})
        q = cg.get("queried_by", {})
        qs = ", ".join(f"{n}" + (f" ({k} pages)" if k else "") for n, k in list(q.items())[:6])
        add(f"| `{t}` | {cg.get('rows', '')} | {cg.get('pages', '')} | "
            f"{', '.join(sorted(s['templates']))} | {len(s['articles'])} | "
            f"{md_escape(qs) or 'none'}{' …' if len(q) > 6 else ''} |")
    drawn = Counter(r["article"] for r in res["tables"]
                    if r["kind"] == 3 and r["reason"].startswith("rows drawn"))
    add("")
    add(f"Tables whose rows are drawn by a query, module or DPL: {sum(drawn.values())}, on "
        + ", ".join(f"{a} ({n})" for a, n in drawn.most_common()) + ".")
    add("")
    add("## Kind 4")
    add("")
    k4 = Counter(r["reason"] for r in res["tables"] if r["kind"] == 4)
    for reason, n in k4.most_common():
        add(f"- {reason}: {n} tables")
    add(f"- patch notes: {c['patch_note_tables']:,} tables on "
        f"{sum(1 for v in res['articles'].values() if v.get('patch_note_tables'))} articles")
    add("")
    add("## Not measured")
    add("")
    add("- Values beside the names: a kind-1 table is paired with its repository by "
        "the row's subject, not cell by cell. A row present on the page may still "
        "carry a wrong number.")
    add("- Tables in namespaces other than the main one, including data kept in "
        "`Template:` pages that an article transcludes (`Template:Skillingbonus/…`).")
    add("- Page views: *linked from* counts main-namespace articles linking to the "
        "page, the only readership figure the API gives here.")
    add("- The last edit is the article's; the API gives no per-table history.")
    generated = "\n".join(L)

    if path.is_file():
        old = path.read_text(encoding="utf-8")
        if START in old and END in old:
            head, rest = old.split(START, 1)
            _, tail = rest.split(END, 1)
            path.write_text(f"{head}{START}\n{generated}\n{END}{tail}", encoding="utf-8")
            return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"# Wiki tables\n\n{START}\n{generated}\n{END}\n", encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--refresh", action="store_true", help="read the wiki again")
    ap.add_argument("--version", default="1.22")
    ap.add_argument("--sections", type=Path, default=MAIN_SECTIONS)
    ap.add_argument("--no-write", action="store_true")
    args = ap.parse_args()
    res = measure(args.version, args.sections, args.refresh)
    print(json.dumps(res["counts"], indent=1))
    if not args.no_write:
        STATE.mkdir(parents=True, exist_ok=True)
        (STATE / "wiki-tables.json").write_text(
            json.dumps(compact(res), ensure_ascii=False, indent=1), encoding="utf-8")
        write_md(res, STATE / "wiki-tables.md")


if __name__ == "__main__":
    main()
