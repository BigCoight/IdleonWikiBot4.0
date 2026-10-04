"""Render Gem Shop with set 7's two drafts, saving nothing.

TemplateSandbox takes one page, and Gem Shop needs two: the row template's
draft and Module:Gemshop's. So the article is expanded with the row
template's draft in the sandbox, its module call written as a marker; each
marker is then expanded with the module's draft in the sandbox (its data and
Module:GameTable's draft inline, as render_drafts.py does), and the result is
parsed and scanned. Writes `sandbox/Gem Shop.wiki` and `.html`.

    python .claude/scratch/W28/render_gemshop.py
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects import gemshop
from idleonwikibot.repos.version import Version

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import kind7  # noqa: E402
import render_drafts  # noqa: E402

ARTICLE = "Gem Shop"
ROW = "Template:GemShopTable/row"
CALL = "{{#invoke:Gemshop|costs|{{{NameKey|}}}|{{{Cost|}}}}}"
MARK = "GEMCOSTS[{{{NameKey|}}}~~{{{Cost|}}}]"


def main() -> None:
    wiki = Wiki(DEFAULT_API)
    source = Source.for_version(Version("1.22", sections_root=render_drafts.SECTIONS))
    module = render_drafts.combined("Module:Gemshop", gemshop.gem_shop_data(source, "1.22").text)

    row = wiki.read(ROW) or ""
    for old, new in kind7.ARTICLES[ROW]:
        if row.count(old) != 1:
            raise SystemExit(f"{ROW} does not hold this exactly once:\n{old}")
        row = row.replace(old, new.replace(CALL, MARK), 1)
    live = wiki.read(ARTICLE) or ""
    expanded = wiki._call({"action": "expandtemplates", "formatversion": "2", "title": ARTICLE, "text": live,
                           "prop": "wikitext", "templatesandboxtitle": ROW, "templatesandboxtext": row,
                           "templatesandboxcontentmodel": "wikitext"}, post=True)["expandtemplates"]["wikitext"]

    marks = sorted(set(re.findall(r"GEMCOSTS\[([^\]~]*)~~([^\]]*)\]", expanded)))
    calls = "\n@@\n".join(f"{{{{#invoke:Gemshop|costs|{key}|{cost}}}}}" for key, cost in marks)
    drawn = wiki._call({"action": "expandtemplates", "formatversion": "2", "title": ARTICLE, "text": calls,
                        "prop": "wikitext", "templatesandboxtitle": "Module:Gemshop",
                        "templatesandboxtext": module, "templatesandboxcontentmodel": "Scribunto"},
                       post=True)["expandtemplates"]["wikitext"].split("\n@@\n")
    if len(drawn) != len(marks):
        raise SystemExit(f"{len(marks)} marks, {len(drawn)} drawn")
    for (key, cost), text in zip(marks, drawn, strict=True):
        expanded = expanded.replace(f"GEMCOSTS[{key}~~{cost}]", text)

    kept = re.sub(r"\[\[\s*Category\s*:(?!\s*" + re.escape(render_drafts.GADGET_CATEGORY) + r")[^\]]*\]\]", "",
                  expanded)
    (HERE / "sandbox" / f"{ARTICLE}.wiki").write_text(kept, encoding="utf-8", newline="\n")
    parsed = wiki._call({"action": "parse", "formatversion": "2", "title": ARTICLE, "text": expanded,
                         "prop": "text", "disablelimitreport": "1"}, post=True)["parse"]["text"]
    (HERE / "sandbox" / f"{ARTICLE}.html").write_text(parsed, encoding="utf-8", newline="\n")
    body = re.sub(r"<style[^>]*>.*?</style>", "", parsed, flags=re.S)
    print(json.dumps({
        "article": ARTICLE, "purchases with cost lines": len(marks),
        "errors": parsed.count('class="error"') + parsed.count("scribunto-error"),
        "leaked": len(re.findall(r"\{\{|\}\}", body)), "marks left": parsed.count("GEMCOSTS["),
        "level boxes": parsed.count('class="gt-level"'), "cost lines": parsed.count('class="gt-calc-cost"'),
        "gadget category": render_drafts.GADGET_CATEGORY in expanded,
    }))


if __name__ == "__main__":
    main()
