"""Read-only: every #invoke of a module that draws through Module:GameTable,
on articles and templates, grouped by module and function."""
import collections
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

HERE = Path(__file__).parent
w = Wiki(DEFAULT_API)
mods = [m for m in json.load(open(HERE / "survey.json", encoding="utf-8"))["modules"] if "/sandbox" not in m]
INV = re.compile(r"\{\{\s*#invoke:\s*([^|}]+?)\s*\|\s*([^|}]+?)\s*(\|[^{}]*(?:\{\{[^{}]*\}\}[^{}]*)*)?\}\}", re.I)
calls = collections.defaultdict(list)
for m in mods:
    name = m.split(":", 1)[1]
    pages = [p for p in w.embedded_in(m) if not p.startswith(("User:", "Module:", "Changelog"))]
    texts = {}
    for i in range(0, len(pages), 50):
        texts.update(w.read_many(pages[i:i + 50]))
    for page, text in texts.items():
        for g in INV.finditer(text or ""):
            if g.group(1).strip().replace("_", " ").lower() == name.lower():
                calls[f"{name}|{g.group(2).strip()}"].append((page, (g.group(3) or "").strip()))
    print(m, len(pages), flush=True)
json.dump(calls, open(HERE / "invokes.json", "w", encoding="utf-8"), indent=1)
print(len(calls), "module|function pairs")
