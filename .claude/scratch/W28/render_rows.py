"""Render an article whose Cargo rows call a drafted module, saving nothing.

TemplateSandbox takes one page, and such an article needs two: the row
template's draft and the module's. So the article is expanded with the row
template's draft in the sandbox, its module call written as a marker
(ROWCALL[arg~~arg]); each marker is then expanded with the module's draft in
the sandbox (its data and Module:GameTable's draft inline, as render_drafts.py
does), and the result is parsed and scanned. The kind's ``ROW_RENDER`` names
the article, the row template, the module, the call and the data builder.
Writes `sandbox/<Article>.wiki` and `.html`.

    python .claude/scratch/W28/render_rows.py 7
"""

from __future__ import annotations

import importlib
import json
import re
import sys
from pathlib import Path

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.version import Version

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import render_drafts  # noqa: E402

CALL = re.compile(r"^\{\{#invoke:([^|]+)\|([^|]+)\|(.*)\}\}$", re.S)


def main() -> None:
    kind = importlib.import_module("kind" + sys.argv[1])
    spec = kind.ROW_RENDER
    article, row_title, module_title = spec["article"], spec["row"], spec["module"]
    found = CALL.match(spec["call"])
    if found is None:
        raise SystemExit(f"not a module call: {spec['call']}")
    name, function, args = found.groups()
    # The call's arguments: each a template parameter, {{{Name|}}}.
    params = re.findall(r"\{\{\{[^{}]*\}\}\}", args)
    mark = "ROWCALL[" + "~~".join(params) + "]"

    wiki = Wiki(DEFAULT_API)
    source = Source.for_version(Version("1.22", sections_root=render_drafts.SECTIONS))
    module = render_drafts.combined(module_title, spec["builder"](source, "1.22").text)

    row = wiki.read(row_title) or ""
    for old, new in kind.ARTICLES[row_title]:
        if row.count(old) != 1:
            raise SystemExit(f"{row_title} does not hold this exactly once:\n{old}")
        row = row.replace(old, new.replace(spec["call"], mark), 1)
    live = wiki.read(article) or ""
    expanded = wiki._call({"action": "expandtemplates", "formatversion": "2", "title": article, "text": live,
                           "prop": "wikitext", "templatesandboxtitle": row_title, "templatesandboxtext": row,
                           "templatesandboxcontentmodel": "wikitext"}, post=True)["expandtemplates"]["wikitext"]

    marks = sorted(set(re.findall(r"ROWCALL\[([^\]]*)\]", expanded)))
    calls = "\n@@\n".join("{{#invoke:" + name + "|" + function + "|" + "|".join(one.split("~~")) + "}}"
                          for one in marks)
    drawn = wiki._call({"action": "expandtemplates", "formatversion": "2", "title": article, "text": calls,
                        "prop": "wikitext", "templatesandboxtitle": module_title,
                        "templatesandboxtext": module, "templatesandboxcontentmodel": "Scribunto"},
                       post=True)["expandtemplates"]["wikitext"].split("\n@@\n")
    if len(drawn) != len(marks):
        raise SystemExit(f"{len(marks)} marks, {len(drawn)} drawn")
    for one, text in zip(marks, drawn, strict=True):
        expanded = expanded.replace(f"ROWCALL[{one}]", text)

    kept = re.sub(r"\[\[\s*Category\s*:(?!\s*" + re.escape(render_drafts.GADGET_CATEGORY) + r")[^\]]*\]\]", "",
                  expanded)
    stem = article.replace("/", " - ")
    (HERE / "sandbox" / f"{stem}.wiki").write_text(kept, encoding="utf-8", newline="\n")
    parsed = wiki._call({"action": "parse", "formatversion": "2", "title": article, "text": expanded,
                         "prop": "text", "disablelimitreport": "1"}, post=True)["parse"]["text"]
    (HERE / "sandbox" / f"{stem}.html").write_text(parsed, encoding="utf-8", newline="\n")
    body = re.sub(r"<style[^>]*>.*?</style>", "", parsed, flags=re.S)
    print(json.dumps({
        "article": article, "rows calling the module": len(marks), "drawn": sum(1 for one in drawn if one),
        "errors": parsed.count('class="error"') + parsed.count("scribunto-error"),
        "leaked": len(re.findall(r"\{\{|\}\}", body)), "marks left": parsed.count("ROWCALL["),
        "level boxes": parsed.count('class="gt-level"'), "cost lines": parsed.count('class="gt-calc-cost"'),
        "gadget category": render_drafts.GADGET_CATEGORY in expanded,
    }))


if __name__ == "__main__":
    main()
