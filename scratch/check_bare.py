"""Do the templates work with no argument on a page whose title two items share.

Read-only. Both modules go to `action=parse` through TemplateSandbox; only one
page can be sandboxed at a time, so each is checked on its own.
"""

from __future__ import annotations

import pathlib
import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)
LOOKUP = pathlib.Path("wiki/Module_ItemLookup.lua").read_text(encoding="utf-8")

#: Nine Dart Finish is one title over three items, two of them replicas.
#: Wooden Spear is one title over three, two of them outside the Slab.
CASES = [
    ("Nine Dart Finish", "ItemBox", "Module_ItemBox.lua"),
    ("Wooden Spear", "ItemBox", "Module_ItemBox.lua"),
    ("Copper Ore", "ItemBox", "Module_ItemBox.lua"),
    ("Nine Dart Finish", "ItemSources", "Module_ItemSources.lua"),
    ("Wooden Spear", "ItemRecipeTable", "Module_ItemRecipeTable.lua"),
    ("Copper Ore", "ItemUsedIn", "Module_ItemUsedIn.lua"),
    ("Thicc Skin Statue", "ItemSections", "Module_ItemSections.lua"),
]

for title, module, filename in CASES:
    lua = pathlib.Path("wiki") / filename
    # The lookup is required by the module, so it must exist on the wiki for the
    # sandbox to resolve it. Publish-order matters; this reports if it is absent.
    html = WIKI._call({
        "action": "parse", "format": "json", "title": title,
        "text": "{{#invoke:%s|render}}" % module,
        "contentmodel": "wikitext", "prop": "text",
        "templatesandboxtitle": "Module:" + module,
        "templatesandboxtext": lua.read_text(encoding="utf-8"),
        "templatesandboxcontentmodel": "Scribunto",
    }, post=True)["parse"]["text"]["*"]
    flat = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html)).strip()
    bad = "error" in html.lower() and "class=\"error\"" in html
    script = "scribunto" in html.lower()
    print(f"{title:20} {module:16} {'ERROR' if (bad or script) else 'ok   '}  {flat[:110]}")
