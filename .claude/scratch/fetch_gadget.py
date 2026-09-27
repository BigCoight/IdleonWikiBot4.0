"""What the wiki's own JavaScript looks for in the bonus calculators.

The stamp, statue and golden food blocks are driven by a script, so a
replacement has to emit the same hooks or the calculators stop working.
Read-only.
"""

from __future__ import annotations

import pathlib
import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WANTED = ["MediaWiki:Common.js", "MediaWiki:Gadget-bonus.js", "MediaWiki:Gadgets-definition"]
wiki = Wiki(DEFAULT_API)
got = wiki.read_many(WANTED)

for title, text in got.items():
    if text is None:
        print(f"{title}: missing")
        continue
    print(f"=== {title}: {len(text)} bytes")
    hooks = sorted(set(re.findall(
        r"""['"\.]((?:bonusDiv|stampDiv|statueDiv|gfoodDiv|valInput|result[A-Z0-9]?|bonusHead)[A-Za-z0-9_-]*)""",
        text)))
    data = sorted(set(re.findall(r"""(?:data\(|dataset\.|data-)([A-Za-z0-9_-]+)""", text)))
    print(f"  class/id hooks: {hooks}")
    print(f"  data attributes: {data}")

pathlib.Path(".claude/scratch/gadget.js").write_text(
    "\n\n".join(f"/* {t} */\n{v}" for t, v in got.items() if v), encoding="utf-8")
print("\nsaved to scratch/gadget.js")
