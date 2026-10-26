"""The handed-over stylesheets against the wiki's two style rules: one narrow layout, colours from the theme.

The narrow layout starts at 850 px wide (the guide's "Boards" and "Every bot table"), and
TemplateStyles takes no variable in ``@media``, so the number is written at each rule: a
breakpoint other than :data:`NARROW` is reported. Every colour comes from the skin's theme
variables, a literal colour only as a ``var()``'s fallback: a hex colour outside one is reported.
Reads ``wiki/`` only.
"""

from __future__ import annotations

import re
from pathlib import Path

from idleonwikibot.core.wiki.handover import FOLDER

#: Where the narrow layout starts, in px.
NARROW = 850

_BREAKPOINT = re.compile(r"@media[^{]*max-width:\s*(\d+)px")
_HEX = re.compile(r"#[0-9a-fA-F]{3,8}\b")
_FALLBACK = re.compile(r"var\(\s*--[\w-]+\s*,\s*#[0-9a-fA-F]{3,8}\s*\)")


def problems(root: Path = FOLDER) -> list[str]:
    """Each breakpoint other than :data:`NARROW` and each colour outside a ``var()``, by file and line."""
    found: list[str] = []
    for path in sorted(root.glob("*.css")):
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            where = f"{path.name}:{number}"
            found += [f"{where}: breakpoint {width}px, not {NARROW}px"
                      for width in _BREAKPOINT.findall(line) if int(width) != NARROW]
            loose = _HEX.findall(_FALLBACK.sub("", line.split("/*")[0]))
            found += [f"{where}: colour {one} outside a var()" for one in loose]
    return found
