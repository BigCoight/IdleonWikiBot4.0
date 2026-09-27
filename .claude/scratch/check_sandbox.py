"""Parse the whole new sandbox page before it is published. Read-only."""

from __future__ import annotations

import pathlib
import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)
LUA = pathlib.Path("wiki/Module_ItemSources.lua").read_text(encoding="utf-8")
TEXT = pathlib.Path(".claude/scratch/sandbox_new.wiki").read_text(encoding="utf-8")

# Only one page can be sandboxed per parse, and the module is the one worth
# proving. `{{ItemSources|X}}` is `{{#invoke:ItemSources|render|X}}` and nothing
# else, so standing in for it here tests what the reader will actually get.
text = re.sub(r"\{\{ItemSources\|([^}]*)\}\}",
              r"{{#invoke:ItemSources|render|\1}}", TEXT)

answer = WIKI._call({
    "action": "parse", "format": "json", "title": "User:BigCoight/sandbox",
    "text": text, "contentmodel": "wikitext", "prop": "text",
    "templatesandboxtitle": "Module:ItemSources",
    "templatesandboxtext": LUA,
    "templatesandboxcontentmodel": "Scribunto",
}, post=True)
html = answer["parse"]["text"]["*"]

errors = re.findall(r'<(?:strong|span)[^>]*class="[^"]*error[^"]*"[^>]*>(.*?)</', html, re.S)
print(f"{len(html):,} bytes of HTML")
print(f"script errors or template errors: {len(errors)}")
for one in errors:
    print("   ", re.sub(r"<[^>]+>", " ", one)[:200])

tables = re.findall(r"<table.*?</table>", html, re.S)
print(f"\ntables drawn: {len(tables)}")
for one in tables:
    caption = re.search(r"<caption.*?>(.*?)</caption>", one, re.S)
    rows = len(re.findall(r"<tr", one))
    print(f"    {rows - 1:2} rows   {re.sub(r'<[^>]+>', '', caption.group(1)).strip() if caption else '(no caption)'}")

reds = sorted(set(re.findall(r'title="([^"]+) \(page does not exist\)"', html)))
print(f"\nred links: {len(reds)}")
for one in reds:
    print("   ", one)
