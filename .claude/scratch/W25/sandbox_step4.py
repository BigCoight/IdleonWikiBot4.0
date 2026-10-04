"""W25's box placement in a table: the draft drawn on Farming and Power Cauldron,
and a Changes page, under User:BigCoight/sandbox/W25/Placement/.

    python .claude/scratch/W25/sandbox_step4.py
"""

from __future__ import annotations

import sys
from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from sandbox_levelboxes import (  # noqa: E402
    GADGET_CATEGORY,
    diff_table,
    expanded,
    live,
    put,
    without_categories,
)

ROOT = "User:BigCoight/sandbox/W25/Placement"
BASE, DRAFT = HERE / "step3" / "Module_GameTable.live-101009.txt", HERE / "step3" / "Module_GameTable.step4.txt"


def main() -> None:
    wiki = Wiki(DEFAULT_API)
    wiki.log_in(*upload.credentials(None, None))
    revid, text = live(wiki, "Module:GameTable")
    if text.strip() != BASE.read_text(encoding="utf-8").strip():
        raise SystemExit(f"Module:GameTable is at {revid}; rebuild the draft on it")
    draft = DRAFT.read_text(encoding="utf-8")
    for article in ["Farming", "Alchemy/Power Cauldron"]:
        rid, source = live(wiki, article)
        body = expanded(wiki, article, source, "Module:GameTable", draft)
        page = (f"''W25 sandbox: [[{article}]] (revision {rid}) with the draft of Module:GameTable; static text. "
                f"Every change: [[{ROOT}/Changes]].''\n\n" + without_categories(body) + "\n" + GADGET_CATEGORY + "\n")
        print("saved", put(wiki, f"{ROOT}/{article}", page), article)
    changes = ("''W25: the level box in a table cell moves to the cell's top right.''\n\n" +
               diff_table("Module:GameTable", text, draft, f"Live revision {revid}; the draft is the green lines.") +
               f"\n\n* [[{ROOT}/Farming]]\n* [[{ROOT}/Alchemy/Power Cauldron]]\n")
    print("saved", put(wiki, f"{ROOT}/Changes", changes), "Changes")


if __name__ == "__main__":
    main()
