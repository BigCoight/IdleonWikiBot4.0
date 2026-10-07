"""The subjects leave core/: one rename, shared.py split, every import rewritten.

    python .claude/scratch/W34/move_subjects.py

Run once, from the worktree root, after `git mv idleonwikibot/core/wiki/subjects
idleonwikibot/subjects`.
"""
import re
from pathlib import Path

ROOT = Path(".")
SHARED = ROOT / "idleonwikibot" / "subjects" / "shared.py"
DATA_PAGE = ROOT / "idleonwikibot" / "core" / "wiki" / "data_page.py"
CURVES = ROOT / "idleonwikibot" / "core" / "wiki" / "curves.py"

DATA_NAMES = {"JSON_MODEL", "NOTICE", "DataPage"}
CURVE_NAMES = {"whole", "figure", "per_level", "CURVES", "ADD_DECAY_KNEE", "curve", "notation_figure",
               "fitted_curve", "scaling_curve", "FORMS", "curve_text"}

# 1. Cut shared.py into the three files.
text = SHARED.read_text(encoding="utf-8")
head_end = text.index("#: The content model a data page is created under.")
data_start = head_end
data_end = text.index("def scaling(one: object)")
whole_start = text.index("def whole(number: object) -> object:")
whole_end = text.index("#: A parenthesised aside")
curve_start = text.index("def figure(value: float) -> str:")
curve_end = text.index("def without_phrases(text: str, phrases: tuple[str, ...]) -> str:")
data_block = text[data_start:data_end]
whole_block = text[whole_start:whole_end]
curve_block = text[curve_start:curve_end]

DATA_PAGE.write_text('''"""The page type the bot publishes, and the notice every one carries.

A data page (``Module:X/data.json``) is the only kind of page the bot sends
every run; ``data_pages.only_data`` refuses any other.
"""

from __future__ import annotations

from dataclasses import dataclass

''' + data_block.rstrip() + "\n", encoding="utf-8")

CURVES.write_text('''"""Per-level fills as data, and the notation they are written in.

A table publishes a fill as its curve (``curve``, ``fitted_curve``), never as
text, so ``Module:PerLevel`` and the Calculator gadget read the same fields.
``curve_text`` is the bot's own copy of ``Module:PerLevel``'s ``p.plain``: a
shape is added to both, and to the gadget, or to none.
"""

from __future__ import annotations

from typing import Any


''' + whole_block.rstrip() + "\n\n\n" + curve_block.rstrip() + "\n", encoding="utf-8")

rest = text[:data_start] + text[data_end:whole_start] + text[whole_end:curve_start] + text[curve_end:]
rest = rest.replace('"""The page type, its notice, and the helpers more than one subject calls.\n\nThis module builds no page.',
                    '"""The helpers more than one subject calls.\n\nThis module builds no page.')
SHARED.write_text(rest, encoding="utf-8")

# 2. Every import: the new package, and shared's names to their new homes.
IMPORT = re.compile(r"from idleonwikibot\.subjects\.shared import (\([^)]*\)|[^\n]+)")


def split_import(match: re.Match[str]) -> str:
    names = [one.strip() for one in match.group(1).strip("()").replace("\n", " ").split(",") if one.strip()]
    groups = {"idleonwikibot.core.wiki.data_page": [], "idleonwikibot.core.wiki.curves": [],
              "idleonwikibot.subjects.shared": []}
    for name in names:
        base = name.split(" as ")[0].strip()
        if base in DATA_NAMES:
            groups["idleonwikibot.core.wiki.data_page"].append(name)
        elif base in CURVE_NAMES:
            groups["idleonwikibot.core.wiki.curves"].append(name)
        else:
            groups["idleonwikibot.subjects.shared"].append(name)
    return "\n".join(f"from {module} import {', '.join(found)}" for module, found in groups.items() if found)


changed = 0
for path in list((ROOT / "idleonwikibot").rglob("*.py")) + list((ROOT / "tests").rglob("*.py")):
    old = path.read_text(encoding="utf-8")
    new = old.replace("idleonwikibot.core.wiki.subjects", "idleonwikibot.subjects")
    new = new.replace("from idleonwikibot.core.wiki import subjects as", "from idleonwikibot import subjects as")
    new = IMPORT.sub(split_import, new)
    if path == SHARED:
        continue
    if new != old:
        path.write_text(new, encoding="utf-8")
        changed += 1
# shared.py itself needs `whole` from its new home.
rest = SHARED.read_text(encoding="utf-8")
if "from idleonwikibot.core.wiki.curves import whole" not in rest:
    rest = rest.replace("from idleonwikibot.core.bonuses import marks\n",
                        "from idleonwikibot.core.bonuses import marks\nfrom idleonwikibot.core.wiki.curves import whole\n")
    SHARED.write_text(rest, encoding="utf-8")
print(changed, "files rewritten")
