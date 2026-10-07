"""Read-only: every T.draw call in the live modules (saved by fetch_live.py),
with its spec's options, its columns and what each column's cells are built
from, sorted against the agreed column kinds. Writes survey.json."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from luascan import Func, balanced, fields, functions, lex  # noqa: E402

LIVE = HERE / "live"
SKIP = {"GameTable.lua", "Notes.lua", "PerLevel.lua"}

# What a cell's expression calls, in the order a cell is read: the first
# match names its main kind; the rest are listed beside it.
FEATURES = [
    ("costs", r"T\.costs\s*\("),
    ("perLevel", r"T\.perLevel\s*\(|PerLevel\.\w+\s*\(|T\.base\s*\("),
    ("chance", r"T\.chance\s*\(|Chancedisplay"),
    ("amount", r"T\.amount\s*\(|Numdisplay|formatnumber"),
    ("coins", r"Coindisplay"),
    ("bits", r"Bitsdisplay"),
    ("area", r"T\.area\s*\(|\{\{Area\b"),
    ("item", r"ItemDisplay|\{\{Icons\b|\{\{CraftReq|\{\{ItemLink|\{\{Item\b"),
    ("picture", r"\[\[File:"),
    ("text", r"T\.text\s*\(|T\.glyphs\s*\(|T\.withoutTotals\s*\("),
    ("name", r"T\.name\s*\("),
    ("link", r"\[\[(?!File:)"),
    ("exact", r"string\.format\s*\(\s*['\"]%[-0-9.]*[di]|commas\s*\(|formatNum|tostring\s*\(|whole\s*\("),
    ("format", r"string\.format\s*\(\s*['\"]%[-0-9.]*[gfs]"),
    ("tooltip", r"Tooltip"),
    ("template", r"\{\{(?!Numdisplay|Chancedisplay|Coindisplay|Bitsdisplay|Area\b|ItemDisplay|Icons\b|Tooltip|#)[A-Z]"),
    ("parserfn", r"\{\{#"),
    ("expand", r"expandTemplate|:preprocess\s*\(|templateCells"),
    ("cargo", r"mw\.ext\.cargo"),
    ("list", r"table\.concat|\bfor\b|ipairs\s*\(|pairs\s*\("),
    ("html", r"<(?:span|div|small|br|sup|sub|b|i|u|code|abbr)\b"),
    ("calc", r"gtc-|data-calculator|formula"),
]


def features(text: str) -> list[str]:
    return [name for name, pattern in FEATURES if re.search(pattern, text)]


def helper_text(code: str, funcs: dict[str, Func], expr: str, seen: set[str]) -> str:
    """The expression with the bodies of the local helpers it calls appended."""
    out = expr
    for m in re.finditer(r"(?<![.\w])([A-Za-z_]\w*)\s*\(", expr):
        name = m.group(1)
        if name in funcs and name not in seen:
            seen.add(name)
            body = code[funcs[name].start:funcs[name].end]
            out += "\n" + helper_text(code, funcs, body, seen)
        elif name not in seen:
            # An alias: local figure = T.amount
            alias = re.search(r"(?m)^local\s+" + re.escape(name) + r"\s*=\s*([^\n]+)", code)
            if alias and "function" not in alias.group(1):
                seen.add(name)
                out += "\n" + alias.group(1)
    # A local table of functions or strings (PRICED[...], FILE[...]).
    for m in re.finditer(r"\b([A-Z][A-Z_]+)\s*\[", expr):
        tbl = re.search(r"local\s+" + m.group(1) + r"\s*=\s*\{", code)
        if tbl and m.group(1) not in seen:
            seen.add(m.group(1))
            out += "\n" + code[tbl.end() - 1:balanced(code, tbl.end() - 1)]
    return out


def with_locals(code: str, mask: str, spans, expr: str) -> str:
    """The expression with the statements assigning the local variables it reads."""
    out = expr
    for name in set(re.findall(r"(?<![.\w])([a-z_]\w*)(?![\w(])", expr)):
        if name in {"and", "or", "not", "nil", "true", "false", "end", "then", "else", "local"}:
            continue
        declared = any(re.search(r"\blocal\s+(?:[\w\s,]*,\s*)?" + re.escape(name) + r"\b", mask[a:b])
                       for a, b in spans)
        if not declared:
            continue  # a loop variable or a parameter, not a local the cell reads
        for a, b in spans:
            pattern = r"(?m)^[ \t]*(?:local[ \t]+)?" + re.escape(name) + r"[ \t]*(?:\[[^\]\n]*\][ \t]*)?=(?!=)"
            for m in re.finditer(pattern, mask[a:b]):
                start = a + m.end()
                end = mask.find("\n", start)
                # A value opening a table or a call runs to its closing bracket.
                stripped = mask[start:end].lstrip()
                if stripped[:1] in "{(":
                    at = mask.index(stripped[0], start)
                    end = max(end, balanced(mask, at))
                out += "\n" + code[start:end]
    return out


def closure(code: str, mask: str, funcs: list[Func], top: Func) -> list[tuple[int, int]]:
    """The spans of `top` and every local function it calls, transitively."""
    local = {f.name: f for f in funcs if f.local or "." not in f.name}
    spans, todo, seen = [], [top], set()
    while todo:
        f = todo.pop()
        if (f.start, f.end) in seen:
            continue
        seen.add((f.start, f.end))
        spans.append((f.start, f.end))
        for m in re.finditer(r"\b([A-Za-z_]\w*)\s*\(", mask[f.start:f.end]):
            g = local.get(m.group(1))
            if g and g is not f and not g.name.startswith("p."):
                todo.append(g)
    return spans


def var_table(code: str, mask: str, spans: list[tuple[int, int]], var: str):
    """Where a local table `var` is built: its constructor and its appends."""
    built, appended = None, []
    for a, b in spans:
        seg = mask[a:b]
        m = re.search(r"local\s+" + re.escape(var) + r"\s*=\s*\{", seg)
        if m and built is None:
            at = a + m.end() - 1
            built = (at, balanced(mask, at))
        for m in re.finditer(re.escape(var) + r"\s*\[\s*#\s*" + re.escape(var) + r"\s*\+\s*1\s*\]\s*=\s*\{", seg):
            at = a + m.end() - 1
            appended.append((at, balanced(mask, at)))
    return built, appended


def column_list(code: str, mask: str, spans, value: str, at: int):
    """The columns: (id, head, extra keys, spread) for each declared column."""
    cols, spread = [], False
    entries = []
    if value.startswith("{"):
        entries = [(at, balanced(mask, at))]
    else:
        var = re.match(r"[A-Za-z_]\w*", value)
        if var:
            built, appended = var_table(code, mask, spans, var.group(0))
            if built:
                entries.append(built)
            if appended:
                spread = True
                entries += [("append", s) for s in appended]
    for entry in entries:
        if entry[0] == "append":
            a, b = entry[1]
            got = {k: v for k, v, _ in fields(code, mask, a, b) if k}
            cols.append({"id": got.get("id", "?"), "head": got.get("head", ""), "spread": True,
                         "extra": sorted(set(got) - {"id", "head"})})
            continue
        a, b = entry
        for k, v, pos in fields(code, mask, a, b):
            if v.startswith("{"):
                start = code.index("{", pos)
                got = {kk: vv for kk, vv, _ in fields(code, mask, start, balanced(mask, start)) if kk}
                cols.append({"id": got.get("id", "?"), "head": got.get("head", ""),
                             "extra": sorted(set(got) - {"id", "head"})})
            elif k is None and v:
                cols.append({"id": "<expr>", "head": v[:60], "extra": []})
    return cols, spread


def cells_in(code: str, mask: str, spans, funcs_by_name):
    """Each cell id to the expressions that fill it, in the spans."""
    out: dict[str, list[str]] = {}
    for a, b in spans:
        seg = mask[a:b]
        for m in re.finditer(r"\bcells\s*=\s*\{", seg):
            start = a + m.end() - 1
            for k, v, _ in fields(code, mask, start, balanced(mask, start)):
                if k:
                    out.setdefault(k, []).append(v)
        for m in re.finditer(r"\bcells\s*(?:\.([A-Za-z_]\w*)|\[([^\]]+)\])\s*=(?!=)", seg):
            line_end = mask.find("\n", a + m.end())
            expr = code[a + m.end():line_end].strip()
            key = m.group(1) or ("[" + m.group(2).strip() + "]")
            out.setdefault(key, []).append(expr)
    return out


def row_keys(code: str, mask: str, spans) -> set[str]:
    """The fields rows carry besides cells (maxLevel, raw, line, attrs...)."""
    keys: set[str] = set()
    for a, b in spans:
        seg = mask[a:b]
        for m in re.finditer(r"\brows\s*\[\s*#\s*rows\s*\+\s*1\s*\]\s*=\s*\{", seg):
            start = a + m.end() - 1
            keys |= {k for k, _, _ in fields(code, mask, start, balanced(mask, start)) if k}
        for m in re.finditer(r"\b(raw|maxLevel|minLevel|line|attrs|counter|placeholder|digits)\s*=(?!=)", seg):
            keys.add(m.group(1))
    return keys - {"key", "cells"}


def survey_module(path: Path) -> list[dict]:
    src = path.read_text(encoding="utf-8")
    code, mask = lex(src)
    funcs = functions(mask)
    by_name = {f.name: f for f in funcs}
    module = path.stem
    calls = []
    for m in re.finditer(r"\bT\.draw\s*\(", mask):
        pos = m.start()
        inside = [f for f in funcs if f.start <= pos < f.end]
        if not inside:
            continue
        inner = min(inside, key=lambda f: f.end - f.start)
        top = max(inside, key=lambda f: f.end - f.start)
        spans = closure(code, mask, funcs, top)
        paren = mask.index("(", pos)
        args = fields(code, mask, paren, balanced(mask, paren))
        spec_expr = args[1][1] if len(args) > 1 else ""
        spec: dict[str, str] = {}
        cols, spread = [], False
        if spec_expr.startswith("{"):
            start = code.index("{", args[1][2])
            entries = fields(code, mask, start, balanced(mask, start))
        else:
            built, appended = var_table(code, mask, [(inner.start, inner.end)] + spans, spec_expr.strip())
            entries = fields(code, mask, *built) if built else []
            # spec.x = ... assignments
            for mm in re.finditer(re.escape(spec_expr.strip()) + r"\.(\w+)\s*=(?!=)", mask[top.start:top.end]):
                line_end = mask.find("\n", top.start + mm.end())
                entries.append((mm.group(1), code[top.start + mm.end():line_end].strip(), top.start + mm.end()))
        for k, v, at in entries:
            if k is None:
                continue
            spec[k] = v
            if k == "columns":
                vat = code.index(v[0], at) if v else at
                cols, spread = column_list(code, mask, spans, v, vat)
        cells = cells_in(code, mask, spans, by_name)
        local = {f.name: f for f in funcs if f.local}
        col_out = []
        for c in cols:
            ident = c["id"]
            plain_id = re.fullmatch(r"\s*['\"](\w+)['\"]\s*", ident)
            c["id"] = plain_id.group(1) if plain_id else ident
            exprs = cells.get(c["id"], [])
            if not plain_id and not exprs:
                c["spread"] = True
                exprs = [e for k, v in cells.items() if k.startswith("[") for e in v]
            text = "\n".join(helper_text(code, local, with_locals(code, mask, spans, e), set()) for e in exprs)
            col_out.append({**c, "exprs": exprs, "features": features(text) if exprs else []})
        calls.append({
            "module": module, "function": top.name, "inner": inner.name,
            "name": spec.get("name", "").strip("'\""),
            "options": {k: v[:80] for k, v in spec.items() if k not in ("columns", "rows")},
            "spread": spread, "columns": col_out, "rowkeys": sorted(row_keys(code, mask, spans)),
            "module_features": features(code[top.start:top.end]),
            "line": src.count("\n", 0, pos) + 1,
        })
    return calls


def main() -> None:
    every = []
    for path in sorted(LIVE.glob("*.lua")):
        if path.name in SKIP or "sandbox" in path.name.lower():
            continue
        every += survey_module(path)
    json.dump(every, open(HERE / "survey.json", "w", encoding="utf-8"), indent=1)
    print(len(every), "T.draw calls in", len({c["module"] for c in every}), "modules")


if __name__ == "__main__":
    main()
