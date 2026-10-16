"""Create the Pack Mule pages: the data page, the module, its doc, and a review page under the account's sandbox.

    python .claude/scratch/W60/publish_packmule.py <scratch dir> [--go]

The three Module: pages must not exist; the review page is the account's own and is rewritten.
"""
import json
import sys

sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

SP = sys.argv[1]
GO = "--go" in sys.argv


def read(name: str) -> str:
    return open(f"{SP}/{name}", encoding="utf8", newline="").read().replace("\r\n", "\n")


w = Wiki(DEFAULT_API)
w.log_in(*upload.credentials(None, None))
review = f"User:{w.account.split('@')[0]}/sandbox/Pack Mule Crafter Guide"
data = read("PackMule.data.json")
plan = [
    ("Module:PackMule/data.json", data, "json", "Pack Mule Crafter lists: the recipes to craft, in order, and the materials they take", "Module_PackMule_data.json"),
    ("Module:PackMule", read("PackMule.lua"), "", "Lays out the Pack Mule Crafter lists", "Module_PackMule.lua"),
    ("Module:PackMule/doc", read("PackMule_doc.wiki"), "", "What this module is, and where its help is", "Module_PackMule_doc.wiki"),
    (review, read("guide_article.wiki"), "", "Review draft", None),
]
for title, text, model, summary, local in plan:
    g = w._call({"action": "query", "format": "json", "titles": title})
    exists = "missing" not in next(iter(g["query"]["pages"].values()))
    print(title, "EXISTS" if exists else "new", len(text))
    if exists and title.startswith("Module:"):
        raise SystemExit(f"{title} exists")
    if not GO:
        continue
    w.edit(title, text, summary, content_model=model)
    saved = w.read(title) or ""
    assert (json.loads(saved) == json.loads(text)) if model == "json" else saved.replace("\r\n", "\n").strip() == text.strip()
    if local and not local.endswith("data.json"):
        open(f"wiki/{local}", "w", encoding="utf8", newline="").write(saved)
    print("  saved")
if GO:
    pages = json.load(open("wiki/_pages.json", encoding="utf8"))
    for title, file in (("Module:PackMule", "Module_PackMule.lua"), ("Module:PackMule/doc", "Module_PackMule_doc.wiki")):
        if not any(one["title"] == title for one in pages):
            pages.append({"file": file, "title": title})
    json.dump(pages, open("wiki/_pages.json", "w", encoding="utf8", newline=""), indent=1, ensure_ascii=False)
