"""Publishes the module and template drafts: each saved only while the live text is the one its draft was built on.

    python .claude/scratch/W54/publish_modules.py [--go]
"""

from __future__ import annotations

import argparse
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))

from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

SUMMARIES = {
    "Module:Talent": "Talent cards draw the game's bounds on a bonus, buff times, cast picks, the screen's total, "
                     "skills, Polytheism's god, code-set caps and the Liquid Shop book's dream ranges",
    "Module:Worlds": "Totems take the game's names and pictures; a feature takes the wiki's picture from the data",
    "Module:Skilling": "A catching node is named by its nest, as the game names it",
    "Module:Killroy": "The ten-ball offer shows how many the shop sells a week",
    "Module:Laboratory": "No Bubble Left Behind shows the bubbles it levels, from the game's code",
    "Module:Caverns": "The Bell's ring bonuses and clean chances, and the harp strings' note shares and opal odds, "
                      "from the game",
    "Module:PostOffice": "The calculator's picture comes from the data",
    "Module:NPC": "appears: when the game shows an NPC",
    "Template:NPCInfobox/Box": "Shown line: when the game shows the NPC",
}


def title_of(stem: str) -> str:
    return "Template:NPCInfobox/Box" if stem == "Template_NPCInfobox_Box" else stem.replace("_", ":", 1)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--go", action="store_true")
    args = parser.parse_args()
    wiki = Wiki(DEFAULT_API)
    plan = []
    for draft in sorted((HERE / "drafts").glob("*.draft")):
        if draft.name.endswith(".notes.draft"):
            continue
        title = title_of(draft.stem)
        built_on = draft.with_suffix(".live").read_text(encoding="utf-8")
        live = wiki.read(title) or ""
        if live != built_on:
            raise SystemExit(f"{title} changed since its draft was built")
        plan.append((title, draft.read_text(encoding="utf-8")))
        print(f"{title}: ready, {len(live):,} -> {len(plan[-1][1]):,} bytes")
    if not args.go:
        return 0
    wiki.log_in(*upload.credentials(None, None))
    pages = json.loads((ROOT / "wiki" / "_pages.json").read_text(encoding="utf-8"))
    for title, text in plan:
        built_on = (HERE / "drafts" / f"{title.replace(':', '_').replace('/', '_')}.live").read_text(encoding="utf-8")
        if (wiki.read(title) or "") != built_on:
            raise SystemExit(f"{title} moved")
        wiki.edit(title, text, SUMMARIES[title])
        print(f"saved {title}")
        local = next((one.get("file") for one in pages if one.get("title") == title), None)
        if local:
            (ROOT / "wiki" / local).write_text(wiki.read(title) or "", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
