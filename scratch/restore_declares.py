"""Put back the #cargo_declare blocks the doc rewrite cut off.

The rewrite spliced at `</noinclude>` and the declare sits just before it, so
the block is taken from git and re-inserted under its heading.
"""

from __future__ import annotations

import pathlib
import re
import subprocess

NAMES = [
    "Template_ItemDataStore", "Template_ItemRecipeStepStore",
    "Template_ItemRecipeStore", "Template_ItemSourceStore",
    "Template_ItemUsesStore", "Template_StampDataStore",
]

for name in NAMES:
    rel = f"wiki/{name}.wiki"
    old = subprocess.run(
        ["git", "show", f"HEAD:{rel}"], capture_output=True, text=True, check=True,
    ).stdout
    found = re.search(r"\{\{#cargo_declare:.*?\n\}\}(?=</noinclude>)", old, re.S)
    assert found, name
    declare = found.group(0)

    path = pathlib.Path(rel)
    text = path.read_text(encoding="utf-8")
    assert "#cargo_declare" not in text, name
    at = text.index("</noinclude>")
    path.write_text(text[:at] + declare + text[at:], encoding="utf-8")
    print(f"{name}: restored {declare.count(chr(10))} lines of declaration")
