"""Parse every drafted demo page at its target title. Read-only, nothing saved."""

from __future__ import annotations

import json
import pathlib
import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)
ROOT = "User:BigCoight/sandbox/"
pages = json.loads(pathlib.Path(".claude/scratch/demo_pages.json").read_text(encoding="utf-8"))

bad = 0
for one in pages:
    text = pathlib.Path(one["file"]).read_text(encoding="utf-8")
    html = WIKI._call({
        "action": "parse", "format": "json", "title": ROOT + one["name"],
        "text": text, "contentmodel": "wikitext", "prop": "text",
    }, post=True)["parse"]["text"]["*"]
    errors = re.findall(r'class="[^"]*scribunto-error[^"]*"', html)
    boxed = 'class="error"' in html
    captions = [re.sub(r"<[^>]+>", "", c).strip()
                for c in re.findall(r"<caption[^>]*>(.*?)</caption>", html, re.S)]
    infobox = "portable-infobox" in html or "pi-item" in html
    if errors or boxed:
        bad += 1
        flat = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html))
        print(f"  FAIL {one['name']}: {flat[:200]}")
    else:
        print(f"  ok   {one['name']:32} box={'y' if infobox else 'n'} "
              f"tables={len(re.findall(r'<table', html))} {captions}")
print(f"\n{len(pages) - bad} of {len(pages)} render clean")
