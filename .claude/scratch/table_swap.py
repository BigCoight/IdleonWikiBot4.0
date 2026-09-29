"""Swap typed tables for module calls, carrying every editor-written cell to a notes page.

Shared by the subjects drawn through Module:GameTable. A subject's config (a
small script calling `run`) lists its tables:

    Table(page=..., marker=..., call=..., name=..., key=..., columns=[...], game=[...], draft=...)

    page     the article
    marker   text that occurs in the live table and nowhere else on the page
    call     the module call that replaces the table
    name     the table's name on the notes page (TableNote's first argument)
    key      the id of the column whose text identifies a row (the game's name)
    columns  the ids of the live table's columns, in order
    game     the ids of the columns whose text is the game's
    draft    the call's key in the drafts file (draft_any.py's output)

Every live cell is compared with the drafted cell of the same row and column,
after both are reduced to plain text (templates, tags, links, amounts and case
set aside). A cell that differs becomes a TableNote argument, word for word,
when its column is the editors' or when it holds wiki markup the game's text
does not (a link, a template, a picture, an inner table); otherwise the game's
text is drawn and the difference is reported. Rows only on the wiki or only in
the game are reported.

A page is refused if a replaced table holds a store call, if a row cannot be
paired, if its store calls differ in number before and after, if a second build
differs, or (with --go) if a needed note line is not on the notes page as saved.
"""

from __future__ import annotations

import difflib
import html
import json
import pathlib
import re
import sys
from dataclasses import dataclass, field
from difflib import SequenceMatcher

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from skill_mastery_migrate import STORES, spans  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

DIFFS = ROOT / ".claude" / "scratch" / "table_swap_diffs"
MARKUP = re.compile(r"\[\[|\{\{|<table|<ul|<li|\[http|†|‡", re.I)


@dataclass
class Table:
    page: str
    marker: str
    call: str
    name: str
    key: str
    columns: list[str]
    game: list[str]
    draft: str
    #: Pair live rows with the game's by position, for a table with no column
    #: naming its rows (a bonus list drawn in the game's order).
    by_order: bool = False
    #: Pair live rows with the game's by the drafted text of this column (a
    #: figure each row has uniquely), where the wiki lists rows in another order
    #: and no column names them.
    match_on: str | None = None
    #: Entries a row holds side by side (the pristine charms, two to a row);
    #: each is compared as a row of its own.
    per_row: int = 1
    #: A row template (SummoningBattle/Row): each row is one call to it, and the
    #: columns are its parameters. The draft is the module's unexpanded calls.
    template: str | None = None
    #: The rows are template calls standing outside any table (a run of
    #: {{guildbonus}} boxes): the call replaces the run from the first call to
    #: the end of the last.
    region: bool = False
    #: Live rows the wiki keeps as placeholders for rows the game has not
    #: filled (Star Signs' "Unknown"), by their key's text: dropped, and reported.
    drops: tuple[str, ...] = ()
    #: A template that opens the table ({{Alchemy/Liquidshophead}}): the table
    #: runs from its call to the next |}.
    opener: str | None = None
    #: Game columns whose drawn value always stands: a live cell there is carried
    #: only for a footnote or calculator, never for words or figures of its own
    #: (the Vault's costs, where the wiki adds a total worked out on its own terms).
    strict: tuple[str, ...] = ()
    #: Editors' columns carried under another argument name, which the module
    #: draws beside the game's own cell rather than in its place (Coral Reef's
    #: coral names, beside the game's coral picture).
    rename: dict[str, str] = field(default_factory=dict)
    #: The table is the game's throughout (figures the module computes): it is
    #: replaced as it stands, with no row compared; `carried` holds the
    #: editors' notes on it, each a whole TableNote line, chosen by the config.
    whole: bool = False
    carried: tuple[str, ...] = ()
    #: The marker is a call standing alone (another module's
    #: {{#invoke:BubbleQuickLook|...}}): it is replaced by the table's call.
    literal: bool = False
    #: The sandbox shows the table inside the page from the first string to the
    #: second after it (a cauldron's input panel, which the level calculators need).
    sandbox_context: tuple[str, str] | None = None


@dataclass
class Result:
    notes: list[str] = field(default_factory=list)
    changed: list[str] = field(default_factory=list)
    refused: list[str] = field(default_factory=list)


def split_top(text: str, sep: str) -> list[str]:
    """`text` split at `sep` outside [[ ]] and {{ }}."""
    parts, depth, start, at = [], 0, 0, 0
    while at < len(text):
        pair = text[at:at + 2]
        if pair in ("[[", "{{"):
            depth += 1
            at += 2
            continue
        if pair in ("]]", "}}"):
            depth = max(0, depth - 1)
            at += 2
            continue
        if depth == 0 and text.startswith(sep, at):
            parts.append(text[start:at])
            at += len(sep)
            start = at
            continue
        at += 1
    parts.append(text[start:])
    return parts


def strip_attrs(cell: str) -> str:
    """A cell's content without a leading `attr="..."|`."""
    parts = split_top(cell, "|")
    if len(parts) > 1 and re.fullmatch(r"\s*([\w-]+\s*=\s*(\"[^\"]*\"|'[^']*'|[\w%#-]+)\s*)+", parts[0]):
        return "|".join(parts[1:]).strip()
    return cell.strip()


def parse_rows(table: str) -> list[dict[str, object]]:
    """A wikitable's rows, read line by line with nested tables kept inside their cell.

    Each row is ``{"line": <its |- line's attributes>, "cells": [...], "text": <its
    lines as written>, "header": <whether it has heading cells>}``. A row breaks
    only at the outer table's |- lines; a line opening with ``||`` is a new cell.
    """
    rows: list[dict[str, object]] = []
    row: dict[str, object] = {"line": "", "cells": [], "lines": [], "header": False}
    depth = 0
    for line in table.split("\n")[1:]:
        cells: list[str] = row["cells"]  # type: ignore[assignment]
        lines: list[str] = row["lines"]  # type: ignore[assignment]
        if depth > 0:
            if cells:
                cells[-1] += "\n" + line
            lines.append(line)
            if line.startswith("{|"):
                depth += 1
            elif line.startswith("|}"):
                depth -= 1
            continue
        if line.startswith("|}"):
            break
        if line.startswith("|-"):
            rows.append(row)
            row = {"line": line[2:].strip(), "cells": [], "lines": [], "header": False}
            continue
        if line.startswith("|+"):
            continue
        if line.startswith("!"):
            row["header"] = True
            lines.append(line)
            continue
        if line.startswith("{|"):
            depth += 1
            if cells:
                cells[-1] += "\n" + line
            lines.append(line)
            continue
        if line.startswith("|"):
            content = line[2:] if line.startswith("||") else line[1:]
            for part in split_top(content, "||"):
                cells.append(strip_attrs(part))
            lines.append(line)
        elif cells:
            cells[-1] += "\n" + line
            lines.append(line)
    rows.append(row)
    out = []
    for one in rows:
        if one["header"] or not one["cells"]:
            continue
        out.append({"line": one["line"], "cells": one["cells"], "text": "\n".join(one["lines"]), "header": False})  # type: ignore[arg-type]
    return out


def rows_of(table: str) -> list[list[str]]:
    """A wikitable's data rows as lists of cells (header rows left out)."""
    return [list(one["cells"]) for one in parse_rows(table)]  # type: ignore[call-overload]


def row_texts(table: str) -> list[str]:
    """A wikitable's data rows as written (without their |- line), in rows_of's order."""
    return [str(one["text"]) for one in parse_rows(table)]


def row_lines(table: str) -> list[str]:
    """The attributes on each data row's |- line (a highlight), in rows_of's order; "" for none."""
    return [str(one["line"]) for one in parse_rows(table)]


#: Templates that add to a cell rather than show a value: a footnote, a calculator.
ADDS = re.compile(r"\{\{\s*(?:refn|efn|calculator|note)\s*\|", re.I)


def same_line(live: str, drawn: str) -> bool:
    """Whether two |- lines' attributes are the same, spacing and quotes aside."""
    return re.sub(r"[\s'\"]", "", live) == re.sub(r"[\s'\"]", "", drawn)


def escaped(text: str) -> str:
    """Wikitext with its top-level bars written {{!}}, to sit in a template argument."""
    return "{{!}}".join(split_top(text, "|"))


def plain(text: str) -> str:
    """A cell reduced to comparable text."""
    t = re.sub(r'<span[^>]*data-simple-tooltip="([^"]*)"[^>]*>[^<]*</span>', r"\1", text)
    t = re.sub(r"\{\{\s*Numdisplay\s*\|([^}|]*)[^}]*\}\}", r"\1", t, flags=re.I)
    t = re.sub(r"\{\{\s*Chancedisplay\s*\|([^}|]*)[^}]*\}\}", lambda m: f"chance{float(m.group(1)):g}", t, flags=re.I)
    t = re.sub(r'<span class="tooltip" data-sort-value="([^"]*)"[^>]*>[^<]*<span class="text-only">[^<]*</span></span>',
               lambda m: f"chance{float(m.group(1)):g}", t)
    t = re.sub(r"\{\{[^{}]*\|text=([^{}|]*)\}\}", r"\1", t)
    t = re.sub(r"\{\{[^{}]*\}\}", "", t)
    t = re.sub(r"\[\[File:[^\]]*\]\]", "", t)
    t = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", t)
    t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    t = t.lower().replace(",", "").replace("×", "x")
    t = re.sub(r"(\d+(?:\.\d+)?)\s*([kmbt])\b", lambda m: f"{float(m.group(1)) * SCALE[m.group(2)]:.0f}", t)
    # Every figure at six significant digits: 1.2e+23 and 120000000000000000000000
    # are one number, and 1.80 is 1.8.
    t = re.sub(r"\d+(?:\.\d+)?(?:e[+-]?\d+)?", lambda m: f"{float(m.group(0)):.6g}", t)
    return re.sub(r"[\s.!'’]+", "", t)


#: The ladder the wiki writes figures with (10M, 5000M, 100B).
SCALE = {"k": 1e3, "m": 1e6, "b": 1e9, "t": 1e12}


def files(text: str) -> list[str]:
    """The pictures a cell shows, as file names compared without case or underscores."""
    names = re.findall(r"\[\[\s*(?:File|Image):([^|\]]+)", text, re.I)
    names += re.findall(r"\{\{\s*Icons\s*\|([^|}]+)", text, re.I)
    return [re.sub(r"\.(png|gif|jpg)$", "", re.sub(r"[\s_]+", " ", name).strip().lower()) for name in names]


def unnumbered(text: str) -> str:
    """A cell without the number templates a module draws itself."""
    return re.sub(r"\{\{\s*(?:Numdisplay|Chancedisplay)\s*\|[^{}]*\}\}", "", text, flags=re.I)


def table_rows(text: str, table: Table) -> list[list[str]]:
    """A table's rows: its cells, or, for a row template, each call's parameters in column order."""
    if table.template is None:
        return rows_of(text)
    starts = [m.start() for m in template_calls(text, table.template)]
    out = []
    for at in starts:
        start = text[at:at + 2 + len(table.template)]
        depth, end = 0, at
        while end < len(text):
            if text.startswith("{{", end):
                depth += 1
                end += 2
                continue
            if text.startswith("}}", end):
                depth -= 1
                end += 2
                if depth == 0:
                    break
                continue
            end += 1
        inner = text[at + len(start):end - 2]
        params = {}
        position = 0
        for part in split_top(inner, "|")[1:]:
            named = re.match(r"\s*([\w-]+)\s*=", part)
            if named:
                params[named.group(1)] = part[named.end():].strip()
            else:
                # A positional argument: 1, 2, 3 ...
                position += 1
                params[str(position)] = part.strip()
        out.append([params.get(column, "") for column in table.columns])
    return out


def table_spans(text: str, table: Table) -> list[tuple[int, int]]:
    """The page's tables: those opened by {| and, for a table naming its opener, those its template opens."""
    found = list(spans(text))
    if table.opener:
        for call in template_calls(text, table.opener):
            close = text.find("\n|}", call.start())
            if close >= 0:
                found.append((call.start(), close + 3))
    return found


def template_calls(text: str, template: str) -> list[re.Match[str]]:
    """Where each call to `template` opens, its first letter in either case."""
    first, rest = template[0], template[1:]
    pattern = r"\{\{\s*[" + re.escape(first.upper()) + re.escape(first.lower()) + "]" + re.escape(rest) + r"\s*[|}\n]"
    return list(re.finditer(pattern, text))


def call_end(text: str, at: int) -> int:
    """The end of the template call opening at `at`."""
    depth, end = 0, at
    while end < len(text):
        if text.startswith("{{", end):
            depth += 1
            end += 2
            continue
        if text.startswith("}}", end):
            depth -= 1
            end += 2
            if depth == 0:
                return end
            continue
        end += 1
    return end


def split_rows(rows: list[list[str]], table: Table) -> list[list[str]]:
    """Rows holding `table.per_row` entries side by side, one entry a row; an empty entry is left out."""
    if table.per_row == 1:
        return rows
    width = len(table.columns)
    out = []
    for cells in rows:
        for at in range(0, len(cells), width):
            entry = cells[at:at + width]
            if any(one.strip() for one in entry):
                out.append(entry)
    return out


def pair(key: str, drafted: dict[str, list[str]]) -> str | None:
    if key in drafted:
        return key
    best = max(drafted, key=lambda k: SequenceMatcher(None, key, k).ratio(), default=None)
    if best is not None and SequenceMatcher(None, key, best).ratio() >= 0.8:
        return best
    return None


def swap(text: str, tables: list[Table], drafts: dict[str, str], keys: dict[str, list[str]]) -> tuple[str, Result]:
    """One page: every configured table compared, carried and replaced."""
    result = Result()
    out = text
    edits = []
    for table in tables:
        if table.literal:
            if text.count(table.marker) != 1:
                result.refused.append(f"{table.name}: {text.count(table.marker)} copies of {table.marker!r}")
                continue
            at = text.find(table.marker)
            result.changed.append(f"{table.name}: {table.marker} -> {table.call}")
            edits.append((at, at + len(table.marker), table.call))
            continue
        if table.region and table.template:
            # The run of calls after the marker, up to the table's close (|}) or the
            # page's end: a page with several runs (one a tab) marks each.
            at = text.find(table.marker)
            close = text.find("\n|}", at) if at >= 0 else -1
            calls = [one for one in template_calls(text, table.template)
                     if call_end(text, one.start()) > at and (close < 0 or one.start() < close)] if at >= 0 else []
            if not calls:
                result.refused.append(f"{table.name}: no {table.template} calls follow {table.marker!r}")
                continue
            s, e = calls[0].start(), call_end(text, calls[-1].start())
        else:
            found = [(s, e) for s, e in table_spans(text, table) if table.marker in text[s:e]]
            inner = [(s, e) for s, e in found if not any(o != (s, e) and s <= o[0] and o[1] <= e for o in found)]
            if len(inner) != 1:
                result.refused.append(f"{table.name}: {len(inner)} tables carry {table.marker!r}")
                continue
            s, e = inner[0]
        live_table = text[s:e]
        stores_in_table = len(STORES.findall(live_table))
        if table.whole:
            if stores_in_table:
                result.refused.append(f"{table.name}: {stores_in_table} store calls in a table replaced whole")
                continue
            result.changed.append(f"{table.name}: replaced whole ({len(rows_of(live_table))} live rows)")
            result.notes.extend(table.carried)
            edits.append((s, e, table.call))
            continue
        kept_stores: list[str] = []
        drafted_rows = split_rows(table_rows(drafts[table.draft], table), table)
        # Keys by the draft call where tables share a notes name (one rarity a page).
        game_keys = keys.get(table.draft) or keys[table.name]
        if len(drafted_rows) != len(game_keys):
            result.refused.append(f"{table.name}: {len(drafted_rows)} drafted rows for {len(game_keys)} keys")
            continue
        drafted = {plain(k): (k, cells) for k, cells in zip(game_keys, drafted_rows)}
        # The highlight the module draws on each row, where it draws one.
        drafted_lines = row_lines(drafts[table.draft]) if table.template is None and table.per_row == 1 else []
        drawn_line = ({plain(k): line for k, line in zip(game_keys, drafted_lines)}
                      if len(drafted_lines) == len(game_keys) else {})
        key_at = table.columns.index(table.key)
        seen = set()
        order = list(drafted)
        live_rows = split_rows(table_rows(live_table, table), table)
        chunks = row_texts(live_table) if table.template is None and table.per_row == 1 else []
        highlights = row_lines(live_table) if len(chunks) == len(live_rows) else []
        divider = None
        at = -1
        for row_at, cells in enumerate(live_rows):
            if len(cells) == 1 and len(table.columns) > 1 and len(chunks) == len(live_rows):
                # A row spanning the table (a heading inside it) is the editors':
                # carried whole, drawn before the row that follows it.
                divider = chunks[row_at]
                continue
            if len(cells) != len(table.columns):
                result.refused.append(f"{table.name}: a row has {len(cells)} cells, not {len(table.columns)}: {cells[:2]}")
                continue
            at += 1
            if table.match_on:
                col = table.columns.index(table.match_on)
                by_cell = {plain(cells_[col]): k for k, (_g, cells_) in drafted.items()}
                match = by_cell.get(plain(cells[col]))
            elif table.by_order:
                match = order[at] if at < len(order) else None
            else:
                match = pair(plain(cells[key_at]), {k: v for k, v in drafted.items()})
            if match is None and plain(cells[key_at]) in {plain(one) for one in table.drops}:
                result.changed.append(f"{table.name}: row {cells[key_at][:50]!r}, the wiki's placeholder, is dropped")
                continue
            if match is None:
                result.changed.append(f"{table.name}: row {cells[key_at][:50]!r} is not in the game")
                if any(c.strip() for i, c in enumerate(cells)
                       if table.columns[i] not in table.game and table.columns[i] != "image"):
                    result.refused.append(f"{table.name}: row {cells[key_at][:50]!r} carries editor text and pairs with no game row")
                continue
            seen.add(match)
            game_key, drafted_cells = drafted[match]
            row_args = []
            if highlights and highlights[row_at] and not same_line(highlights[row_at], drawn_line.get(match, "")):
                # The row's own attributes (a highlight) are the editors' where the module draws another.
                row_args.append(f"row={escaped(highlights[row_at])}")
            if divider is not None:
                result.notes.append(f"{{{{TableNote|{table.name}|before {game_key}|raw={escaped(divider)}}}}}")
                divider = None
            args = row_args
            for column, live, new in zip(table.columns, cells, drafted_cells):
                if column in table.strict and not ADDS.search(live):
                    # The game's own value or picture stands; only a footnote or
                    # calculator the editors add to it is carried.
                    continue
                if column == "image":
                    # Pictures compare by file name; plain text sets files aside.
                    if sorted(files(live)) != sorted(files(new)) and live.strip():
                        args.append(f"{table.rename.get(column, column)}={live.strip()}")
                    continue
                if files(live) and sorted(files(live)) != sorted(files(new)):
                    # A cell showing a picture and a name: the wiki's picture stands.
                    args.append(f"{table.rename.get(column, column)}={live.strip()}")
                    continue
                if ADDS.search(live) and not ADDS.search(new) and live.strip():
                    # A footnote or calculator is the editors' addition to the cell: it stands.
                    args.append(f"{table.rename.get(column, column)}={live.strip()}")
                    continue
                if plain(live) == plain(new):
                    continue
                # In the game's column a live cell stands only for what it says beyond
                # the game's text: a word or figure the draft lacks. Links come from
                # Data:Autolink, so a cell that only adds them is the game's.
                beyond = bool(tokens(link_text(live)) - tokens(new))
                # The game holds nothing for this cell: the editors' text stands.
                editors = column not in table.game or not new.strip()
                # The draft could only write X where the game fills a value from a
                # save or a mark nothing names; a live figure there is the editors'.
                # A live cell with no figure or word the draft lacks only drops the
                # mark or cuts a line, and the game's text stands.
                unfilled = (re.search(r"(?<![A-Za-z])X(?![A-WYZa-wyz])", new) is not None
                            and bool(tokens(live) - tokens(new)))
                if editors or unfilled or (beyond and column in table.game and MARKUP.search(unnumbered(live))):
                    if live.strip():
                        args.append(f"{table.rename.get(column, column)}={live.strip()}")
                else:
                    result.changed.append(f"{table.name}: {game_key}: {column} {live.strip()[:60]!r} -> the game's")
            if args:
                # A store call in a carried cell stays on the article, after the
                # module call, so its rows keep the article as their page.
                kept = []
                for at_arg, arg in enumerate(args):
                    for store in reversed(list(STORES.finditer(arg))):
                        end = call_end(arg, store.start())
                        kept.insert(0, arg[store.start():end])
                        arg = arg[:store.start()] + arg[end:]
                    args[at_arg] = arg
                kept_stores.extend(kept)
                result.notes.append(f"{{{{TableNote|{table.name}|{game_key}|" + "|".join(args) + "}}")
        for k, (game_key, _cells) in drafted.items():
            if k not in seen:
                result.changed.append(f"{table.name}: {game_key} is added (in the game, not on the wiki)")
        if len(kept_stores) != stores_in_table:
            result.refused.append(f"{table.name}: {stores_in_table} store calls in the table, "
                                  f"{len(kept_stores)} in cells carried")
            continue
        edits.append((s, e, table.call + "".join("\n" + one for one in kept_stores)))
    for s, e, call in sorted(edits, reverse=True):
        out = out[:s] + call + out[e:]
    return out, result


def link_text(text: str) -> str:
    """A cell with its links and icon templates written as the words they show."""
    t = re.sub(r"\[\[(?!File:)(?:[^|\]]*\|)?([^\]]*)\]\]", lambda m: m.group(1), text)
    # {{Tooltip|hover|shown}} shows its second argument.
    t = re.sub(r"\{\{\s*Tooltip\s*\|[^|}]*\|([^}]*)\}\}", lambda m: m.group(1), t, flags=re.I)
    return re.sub(r"\{\{\s*(?:Icons|ItemDisplay|Skillicon)\s*\|([^|}]*)(?:\|[^}]*?text=([^|}]*))?[^}]*\}\}",
                  lambda m: m.group(2) or m.group(1), t, flags=re.I)


def tokens(text: str) -> set[str]:
    """The figures and words of a cell, in lower case; a lone x (a multiplier mark) is not one."""
    t = re.sub(r"\{\{\s*Numdisplay\s*\|([^}|]*)[^}]*\}\}", r" \1 ", text, flags=re.I)
    t = re.sub(r"\[\[File:[^\]]*\]\]", " ", t)
    t = html.unescape(re.sub(r"</?[A-Za-z][^>]*>", " ", t)).lower().replace(",", "")
    return {w for w in re.findall(r"\d+(?:\.\d+)?|[a-z']+", t) if w != "x"}


def with_box(text: str, subject: str) -> str:
    """The page with `subject` named in its {{TableNotes}} call, adding the call if it has none."""
    m = re.match(r"\{\{TableNotes\|([^}]*)\}\}\n", text)
    if m:
        names = m.group(1).split("|")
        if subject in names:
            return text
        return "{{TableNotes|" + "|".join(names + [subject]) + "}}\n" + text[m.end():]
    return "{{TableNotes|" + subject + "}}\n" + text


#: Filled instead of running when a stage script imports a subject's swap
#: config: (subject, notes page, tables).
COLLECTED: list[tuple[str, str, list[Table]]] = []
COLLECT = False
#: Each collected subject's row keys, by table, in COLLECTED's order.
COLLECTED_KEYS: list[dict[str, list[str]]] = []


def run(subject: str, notes_page: str, tables: list[Table], drafts_path: str,
        keys: dict[str, list[str]], notes_head: str, notes_out: str, go: bool) -> None:
    """Dry run (and with `go`, the edits) for one subject's tables."""
    if COLLECT:
        COLLECTED.append((subject, notes_page, tables))
        COLLECTED_KEYS.append(keys)
        return
    drafts = {k: v["wikitext"] for k, v in json.loads(pathlib.Path(drafts_path).read_text(encoding="utf-8")).items()}
    w = Wiki(DEFAULT_API)
    DIFFS.mkdir(parents=True, exist_ok=True)
    by_page: dict[str, list[Table]] = {}
    for table in tables:
        by_page.setdefault(table.page, []).append(table)
    all_notes: list[str] = []
    plans = []
    for page, page_tables in by_page.items():
        got = w._call({"action": "query", "format": "json", "prop": "revisions",
                       "titles": page, "rvprop": "ids|user", "rvlimit": "1"})
        base = next(iter(got["query"]["pages"].values()))["revisions"][0]
        live = w.read(page) or ""
        new, result = swap(live, page_tables, drafts, keys)
        if new != live:
            new = with_box(new, subject)
        again, _ = swap(new, page_tables, drafts, keys)
        if with_box(again, subject) != new:
            result.refused.append("not idempotent")
        if len(STORES.findall(new)) != len(STORES.findall(live)):
            result.refused.append("store calls differ before and after")
        all_notes += result.notes
        diff = "".join(difflib.unified_diff(live.splitlines(True), new.splitlines(True), page, page + " (new)"))
        (DIFFS / (re.sub(r"[^\w]+", "_", page) + ".diff")).write_text(diff, encoding="utf-8")
        print(f"{page:52} rev {base['revid']} by {base['user']:14} tables {len(page_tables)} "
              f"notes {len(result.notes)} bytes {len(live)}->{len(new)}")
        for one in result.changed:
            print("    changed  " + one)
        for one in result.refused:
            print("    REFUSED  " + one)
        plans.append((page, base, new, live, result))
    if not go:
        # The notes page the swap needs. With --go the live notes page is the
        # editors' by then, and the local copy is synced from it instead.
        pathlib.Path(notes_out).write_text(notes_head + "\n".join(all_notes) + "\n|}\n", encoding="utf-8")
        print(f"{notes_page}: {len(all_notes)} note lines -> {notes_out}")
        return
    # A note is carried when the live notes page holds a note on its table and
    # row: an editor may have reworded it since, and their wording stands.
    saved_text = w.read(notes_page) or ""
    key = re.compile(r"\{\{TableNote\|[^|}]*\|[^|}]*")
    saved = set(saved_text.split("\n")) | {m.group(0) for m in key.finditer(saved_text)}
    missing = [line for line in all_notes
               if line not in saved and not (key.match(line) and key.match(line).group(0) in saved)]
    # A note the page held once and an editor has since removed is the editors'
    # decision: the game's text stands.
    history = w._call({"action": "query", "format": "json", "prop": "revisions", "titles": notes_page,
                       "rvprop": "user|content", "rvslots": "main", "rvlimit": "20"})
    revisions = next(iter(history["query"]["pages"].values())).get("revisions", [])
    earlier = "\n".join(one["slots"]["main"]["*"] for one in revisions[1:])
    w.log_in(*upload.credentials(None, None))
    account = w._call({"action": "query", "format": "json", "meta": "userinfo"})["query"]["userinfo"]["name"]
    removed = [line for line in missing if line in earlier and revisions and revisions[0]["user"] != account]
    for line in removed:
        print(f"  removed from {notes_page} by {revisions[0]['user']}, not carried: {line[:90]}")
    missing = [line for line in missing if line not in removed]
    for line in missing:
        print(f"  note not on {notes_page}: {line[:100]}")
    for page, base, new, live, result in plans:
        if result.refused or missing or new == live:
            print(f"  not written: {page}" + (" (notes not carried)" if missing else ""))
            continue
        got = w._call({"action": "query", "format": "json", "prop": "revisions",
                       "titles": page, "rvprop": "ids", "rvlimit": "1"})
        if next(iter(got["query"]["pages"].values()))["revisions"][0]["revid"] != base["revid"]:
            print(f"  REFUSED  {page}: the page moved since it was read")
            continue
        w.edit(page, new, f"{subject} tables drawn from game data; editors' notes kept on {notes_page}")
        print(f"  written  {page}")


def notes_head(subject: str, tables_doc: str) -> str:
    """The top of a Data:X Notes page: what it is, how to add a note, the tables and their columns."""
    return f"""{{{{MessageBox
| label = PEOPLE
| class = info
| title = Editor-maintained. IdleonWikiBot never writes this page.
| content = Anything the {subject} tables need that the game does not state. [[Module:{subject.replace(' ', '')}]] reads this page's text: saving it updates every table that draws the row.
}}}}

One <code>{{{{tl|TableNote}}}}</code> per line: the table, the row (the name as
the game spells it), and each column to show your own text in. See
[[Template:TableNote]] for the parameters.

== How to add a note ==
# Edit this page.
# Add one line inside the table below, before <code><nowiki>|}}</nowiki></code>: <code><nowiki>{{{{TableNote|table|row|column=text}}}}</nowiki></code>.
# Save. Every table that draws that row shows it.

The tables and their columns:
{tables_doc}

A line that matches no row, or a call missing its closing
<code><nowiki>}}}}</nowiki></code>, is shown in red under the tables that read this page.

{{| class="wikitable sortable"
! Table !! Row !! Note
"""
