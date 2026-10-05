"""Read-only: Divinity's styles and offerings drawn live ({{#invoke:Divinity|...}})
and through the draft generic entry ({{#invoke:GameTable|table|Divinity|...}},
Module:GameTable replaced by live + draft through TemplateSandbox). Saves
nothing. Writes both HTMLs and reports whether they are the same."""
import difflib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

HERE = Path(__file__).parent
w = Wiki(DEFAULT_API)
live = w.read("Module:GameTable")
assert live.rstrip().endswith("return p")
data = (HERE / "Divinity-data.json").read_text(encoding="utf-8")
draft = (HERE / "table.lua").read_text(encoding="utf-8").replace("@@DIVINITY@@", data)
module = live.rstrip()[: -len("return p")] + draft + "\nreturn p\n"
(HERE / "Module_GameTable_draft.lua").write_text(module, encoding="utf-8")


def parse(text, sandbox=False):
    asked = {"action": "parse", "text": text, "title": "Divinity", "prop": "text", "contentmodel": "wikitext",
             "disablelimitreport": "1"}
    if sandbox:
        asked |= {"templatesandboxtitle": "Module:GameTable", "templatesandboxtext": module,
                  "templatesandboxcontentmodel": "Scribunto"}
    body = w._call(asked, post=True)
    return body["parse"]["text"]["*"]


def norm(html):
    return re.sub(r"<!--.*?-->", "", html, flags=re.S).strip()


report = {}
for table in ("styles", "offerings"):
    old = norm(parse("{{#invoke:Divinity|" + table + "}}"))
    new = norm(parse("{{#invoke:GameTable|table|Divinity|" + table + "}}", sandbox=True))
    (HERE / f"{table}_live.html").write_text(old, encoding="utf-8")
    (HERE / f"{table}_draft.html").write_text(new, encoding="utf-8")
    errors = len(re.findall(r'class="error"|scribunto-error', new))
    same = old == new
    report[table] = {"same": same, "errors": errors, "live_bytes": len(old), "draft_bytes": len(new)}
    if not same:
        diff = list(difflib.unified_diff(old.splitlines(), new.splitlines(), "live", "draft", lineterm="", n=1))
        report[table]["diff"] = diff[:60]
print(json.dumps(report, indent=1))
