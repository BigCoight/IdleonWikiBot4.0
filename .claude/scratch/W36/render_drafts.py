"""Render the Gaming article and Divinity's bit prices with the drafts, saving nothing.

Drafts: `Module:Gaming` (with its new `data.json` inline in place of its
`mw.loadJsonData`, `Module:BitDisplay` inline in place of its require, and the
planned `Data:Gaming Notes` lines for the Fertilizer table given to its notes
reader),
`Module:BitDisplay` (its `bits.json` inline), and `Template:Bitsdisplay` as one
`#invoke` of it. TemplateSandbox takes one page, so each `{{#invoke:Gaming|...}}`
and `{{Bitsdisplay|...}}` call in the article is expanded on its own against its
draft and spliced in; the article is then parsed whole and scanned for errors
and leaked braces. Divinity calls `{{Bitsdisplay}}` through
`Template:Divines/row`, so each blessing cost its data page publishes in bits is
expanded the same way. Writes, under `sandbox/`:

- `Gaming.wiki`: the article as a sandbox page would hold it, the Fertilizer
  table added; categories dropped but the gadget's;
- `Gaming.html`: its parse.

    python .claude/scratch/W36/render_drafts.py
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.gaming import gaming_data
from idleonwikibot.repos.version import Version

HERE = Path(__file__).resolve().parent
WIKI = HERE.parents[2] / "wiki"
OUT = HERE / "sandbox"
SECTIONS = HERE.parents[2] / "generated" / "sections"
GADGET_CATEGORY = "Pages using gadget GameCalculator"

#: The article line the Fertilizer table goes under, and the call that draws it.
FERTILIZER_AT = "[[File:Gaming Fertilizer 3.png|32px]]Maximum amount of Sprouts the garden can have.\n"
FERTILIZER_CALL = "{{#invoke:Gaming|fertilizer}}\n"


def bit_display() -> str:
    module = (WIKI / "Module_BitDisplay.lua").read_text(encoding="utf-8")
    bits = (WIKI / "Module_BitDisplay_bits.json").read_text(encoding="utf-8")
    old = "mw.loadJsonData('Module:BitDisplay/bits.json')"
    assert module.count(old) == 1
    return module.replace(old, "mw.text.jsonDecode(" + json.dumps(bits, ensure_ascii=False) + ")")


#: The planned notes page's lines for the Fertilizer table: the live page lacks them,
#: and TemplateSandbox takes one page, so the draft's notes reader is given them.
NOTE = re.compile(r"\{\{TableNote\|fertilizer\|([^|{}]+)\|note=([^{}]*)\}\}")


def planned_notes() -> str:
    """A Lua wrapper over the draft's notes reader answering the planned Fertilizer notes."""
    notes = NOTE.findall((WIKI / "Data_Gaming_Notes.wiki").read_text(encoding="utf-8"))
    table = ", ".join(f"[{json.dumps(row)}] = {json.dumps(text, ensure_ascii=False)}" for row, text in notes)
    return ("(function() local r = T.notes('Data:Gaming Notes'); local get, planned = r.get, { " + table + " }; "
            "r.get = function(t, row) if t == 'fertilizer' and planned[tostring(row)] then "
            "return { 'fertilizer', tostring(row), note = planned[tostring(row)] } end return get(t, row) end; "
            "return r end)()")


def gaming(data_json: str) -> str:
    module = (WIKI / "Module_Gaming.lua").read_text(encoding="utf-8")
    pairs = [("mw.loadJsonData('Module:Gaming/data.json')",
              "mw.text.jsonDecode(" + json.dumps(data_json, ensure_ascii=False) + ")"),
             ("require('Module:BitDisplay')", "(function()\n" + bit_display() + "\nend)()"),
             ("T.notes('Data:Gaming Notes')", planned_notes())]
    for old, new in pairs:
        assert module.count(old) == 1, old
        module = module.replace(old, new)
    return module


def expand(w: Wiki, text: str, title: str, draft: str) -> str:
    got = w._call({"action": "expandtemplates", "format": "json", "text": text, "prop": "wikitext", "title": "Gaming",
                   "templatesandboxtitle": title, "templatesandboxtext": draft,
                   "templatesandboxcontentmodel": "Scribunto"}, post=True)
    result: str = got["expandtemplates"]["wikitext"]
    return result


def scan(html: str) -> list[str]:
    body = re.sub(r"<style.*?</style>", "", html, flags=re.S)
    marks = ('class="error"', "scribunto-error", "{{", "}}", "|*}}", "BAD NUMBER", "1 in INF")
    return [f"{body.count(mark)} x {mark}" for mark in marks if mark in body]


def main() -> int:
    w = Wiki(DEFAULT_API)
    version = Version("1.22", SECTIONS)
    data_json = gaming_data(Source.for_version(version), "1.22").text
    module, bits = gaming(data_json), bit_display()
    article = w.read("Gaming")
    if article.count(FERTILIZER_AT) != 1:
        raise SystemExit("the Fertilizer line is not in the live article once")
    text = article.replace(FERTILIZER_AT, FERTILIZER_AT + FERTILIZER_CALL)
    calls = 0
    for call in sorted(set(re.findall(r"\{\{#invoke:Gaming\|[^{}]*\}\}", text))):
        text = text.replace(call, expand(w, call, "Module:Gaming", module))
        calls += 1
    for call in sorted(set(re.findall(r"\{\{Bitsdisplay\|([^{}|]*)\}\}", text))):
        text = text.replace("{{Bitsdisplay|" + call + "}}",
                            expand(w, "{{#invoke:BitDisplay|main|" + call + "}}", "Module:BitDisplay", bits))
        calls += 1
    text = re.sub(r"\[\[Category:(?!" + re.escape(GADGET_CATEGORY) + r")[^\]]*\]\]", "", text)
    parsed = w._call({"action": "parse", "format": "json", "text": text, "title": "Gaming", "contentmodel": "wikitext",
                      "prop": "text", "disablelimitreport": "1"}, post=True)["parse"]["text"]["*"]
    OUT.mkdir(exist_ok=True)
    (OUT / "Gaming.wiki").write_text(text, encoding="utf-8")
    (OUT / "Gaming.html").write_text(parsed, encoding="utf-8")
    print(f"Gaming: {calls} calls expanded, {len(text):,} characters, problems: {scan(parsed) or 'none'}")
    print(f"  fertilizer cards: {parsed.count('gt-calc-block')} cost blocks, {parsed.count('data-cost-what')} cost lines,"
          f" {parsed.count('data-cost-format=\"bits\"')} in bits, shell box fields: {parsed.count('gtc-field-atshellRank')}")
    costs = []
    for row in re.findall(r"\{\{Divines/row(.*?)\}\}\s*$", w.read("Divinity"), flags=re.S | re.M):
        fields = dict(re.findall(r"\|\s*(\w+)\s*=\s*([^|]*)", row))
        if fields.get("costitem", "").strip() == "Bits":
            costs.append(fields["blessingtotalcost"].strip())
    shown = expand(w, "\n".join(f"* {{{{#invoke:BitDisplay|main|{c}}}}}" for c in costs), "Module:BitDisplay", bits)
    print(f"Divinity: {len(costs)} bit costs, problems: {scan(shown) or 'none'}")
    for cost, line in zip(costs, shown.splitlines(), strict=False):
        print(f"  {cost:>24} -> {re.sub(r'<[^>]+>', '', line)[:60]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
