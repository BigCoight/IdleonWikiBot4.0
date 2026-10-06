"""Read-only: every table already drawn by {{#invoke:GameTable|table|...}} on an
article, rendered with the live Module:GameTable and with the local draft
(TemplateSandbox), compared as HTML. Saves nothing."""
import re
import sys
from pathlib import Path

sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

w = Wiki(DEFAULT_API)
draft = Path("wiki/Module_GameTable.lua").read_text(encoding="utf-8")
CALL = re.compile(r"\{\{#invoke:GameTable\|table\|[^{}]+\}\}")
pages = [one for one in w.embedded_in("Module:GameTable", "0")]
found = []
texts = {}
for at in range(0, len(pages), 50):
    texts.update(w.read_many(pages[at:at + 50]))
for page, text in texts.items():
    for call in sorted(set(CALL.findall(text or ""))):
        found.append((page, call))
print(len(found), "generic calls on", len({page for page, _ in found}), "articles")


def parse(text: str, page: str, sandbox: bool) -> str:
    asked = {"action": "parse", "text": text, "title": page, "prop": "text", "contentmodel": "wikitext",
             "disablelimitreport": "1"}
    if sandbox:
        asked |= {"templatesandboxtitle": "Module:GameTable", "templatesandboxtext": draft,
                  "templatesandboxcontentmodel": "Scribunto"}
    return re.sub(r"<!--.*?-->", "", w._call(asked, post=True)["parse"]["text"]["*"], flags=re.S).strip()


same = 0
for page, call in found:
    a, b = parse(call, page, False), parse(call, page, True)
    same += a == b
    print(f"  {page}: {call}: {'same' if a == b else 'DIFFERS'}")
print(f"{same} of {len(found)} the same")
