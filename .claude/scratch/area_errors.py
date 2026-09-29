"""Which pages in Category:Error Template Area the draft Module:Area mends, unsaved.

Each page is parsed with the draft in place of the live module (TemplateSandbox);
nothing is saved. Prints the pages that still error and the names they pass.

    python .claude/scratch/area_errors.py
"""

from __future__ import annotations

import html
import pathlib
import re
import sys

sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

w = Wiki(DEFAULT_API)
draft = pathlib.Path("wiki/Module_Area.lua").read_text(encoding="utf-8")
# Module:Area/notes is not on the wiki yet: read the notes as the live sandbox does.
draft = draft.replace("mw.loadData('Module:Area/notes')",
                      "require('Module:Notes').read('Data:Area Notes', 'TableNote')")
members = w._call({"action": "query", "format": "json", "list": "categorymembers",
                   "cmtitle": "Category:Error Template Area", "cmlimit": "100"})["query"]["categorymembers"]
fixed, still = [], {}
for member in members:
    title = member["title"]
    got = w._call({"action": "parse", "format": "json", "page": title, "prop": "text|categories",
                   "templatesandboxtitle": "Module:Area", "templatesandboxtext": draft,
                   "templatesandboxcontentmodel": "Scribunto"}, post=True)["parse"]
    if "Error_Template_Area" in [one["*"] for one in got["categories"]]:
        text = html.unescape(html.unescape(got["text"]["*"]))
        still[title] = sorted(set(re.findall(r"No area is named `([^`]*)`", text)))
    else:
        fixed.append(title)
print(f"{len(members)} pages: {len(fixed)} mended, {len(still)} still erroring")
for title, names in still.items():
    print(f"  {title}: {names}")
