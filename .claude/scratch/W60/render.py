"""Render wikitext with action=parse (saves nothing) and scan the HTML.

    python .claude/scratch/W60/render.py <title> <text-file> <out.html>
"""

from __future__ import annotations

import re
import sys

sys.path.insert(0, ".")

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki


def main(title: str, text: str, out: str) -> None:
    wiki = Wiki(DEFAULT_API)
    body = wiki._call({"action": "parse", "title": title, "text": open(text, encoding="utf8").read(),
                       "prop": "text|sections", "contentmodel": "wikitext", "disablelimitreport": "1"}, post=True)
    html = str(body["parse"]["text"]["*"])
    open(out, "w", encoding="utf8").write(html)
    plain = re.sub(r"<style.*?</style>", "", html, flags=re.S)
    print("bytes", len(html), "| errors", len(re.findall(r'class="error"|scribunto-error', html)),
          "| <pre", html.count("<pre"), "| leaked {{ }}", plain.count("{{"), plain.count("}}"),
          "| BAD NUMBER", html.count("BAD NUMBER"), "| 1 in INF", html.count("1 in INF"),
          "| headings", [h["line"] for h in body["parse"]["sections"]],
          "| cards", html.count('class="gt-item'), "| tables", html.count("<table"))


if __name__ == "__main__":
    main(*sys.argv[1:4])
