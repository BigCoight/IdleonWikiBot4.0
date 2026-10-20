"""Lab Rotation, step 2: the live module reads the game's roll; the template makes one call per view.

    python lab_rotation_step2.py <live-module-copy.lua> [--go]

Each page is built on its live text and saved only if its revision has not moved
since the base this change was drafted on. The module's live text must equal the
copy the draft was written from. After saving: purge every page that transcludes
the module, render the Laboratory and the Main Page, and write the saved text to
``wiki/`` (``_pages.json``).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

HERE = Path(__file__).parent
WIKI_DIR = HERE.parents[2] / "wiki"
MODULE, TEMPLATE = "Module:Lab Rotation", "Template:Lab Rotation"
BASE = {MODULE: 91429, TEMPLATE: 88942}
CALLS = (
    "<includeonly>{{#invoke:Lab Rotation|table|weeks=2|from=0}}</includeonly>"
    "<noinclude>{{#invoke:Lab Rotation|table|weeks=101|from=-1}}\n</noinclude>"
)
LOCAL = {MODULE: "Module_Lab_Rotation.lua", TEMPLATE: "Template_Lab_Rotation.wiki",
         "Module:Pacific Time": "Module_Pacific_Time.lua", "Module:Update Schedule": "Module_Update_Schedule.lua"}


def revid(wiki: Wiki, title: str) -> int:
    got = wiki._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids", "rvlimit": "1"})
    return int(next(iter(got["query"]["pages"].values()))["revisions"][0]["revid"])


def scan(html: str) -> dict[str, int]:
    return {"errors": html.count('class="error"') + html.count("scribunto-error"), "leaked": html.count("{{"),
            "pre": html.count("<pre"), "tooltips": html.count("simple-tooltip"), "redlinks": html.count('class="new"')}


def main(drafted_from: str, go: bool) -> None:
    wiki = Wiki(DEFAULT_API)
    module_live, template_live = wiki.read(MODULE), wiki.read(TEMPLATE)
    assert module_live == Path(drafted_from).read_text(encoding="utf-8"), "the live module moved since the draft"
    assert template_live.count("<includeonly>") == 1
    template_new = template_live[: template_live.index("<includeonly>")] + CALLS
    module_new = (HERE / "Module_Lab_Rotation.lua").read_text(encoding="utf-8")
    edits = [
        (MODULE, module_new, "Lab Rotation: the chips, jewel and weekly roll read from the game's data page;"
         " one call draws any number of weeks, dates in Pacific time, a tooltip where Laboratory Bling decides"),
        (TEMPLATE, template_new, "Lab Rotation: one call per view instead of four per week"),
    ]
    for title, text, _summary in edits:
        print(f"{title}: base {BASE[title]}, live {revid(wiki, title)}, {len(text.encode())} bytes")
    if not go:
        return
    wiki.log_in(*upload.credentials(None, None))
    for title, text, summary in edits:
        if revid(wiki, title) != BASE[title]:
            raise SystemExit(f"{title} moved")
        wiki.edit(title, text, summary)
        print("saved", title)
    got = wiki._call({"action": "query", "list": "embeddedin", "eititle": MODULE, "eilimit": "100"})
    embedding = [one["title"] for one in got["query"]["embeddedin"]]
    wiki._call({"action": "purge", "titles": "|".join(embedding), "forcelinkupdate": "1"}, post=True)
    print("purged", embedding)
    for title in ("Laboratory", "Main Page", TEMPLATE):
        print(title, scan(wiki.rendered(title)))
    pages = json.loads((WIKI_DIR / "_pages.json").read_text(encoding="utf-8"))
    listed = {one["title"] for one in pages}
    for title, name in LOCAL.items():
        (WIKI_DIR / name).write_text(wiki.read(title), encoding="utf-8")
        if title not in listed:
            pages.append({"file": name, "title": title})
    (WIKI_DIR / "_pages.json").write_text(json.dumps(pages, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("local copies written:", sorted(LOCAL))


if __name__ == "__main__":
    main(sys.argv[1], "--go" in sys.argv)
