"""The sandbox modules and their data: each draft module reading its own ``/sandbox/data.json``.

    python .claude/scratch/W54/sandbox.py [--go]

A draft (drafts/<title>.draft, from drafts.py) is saved at ``Module:<X>/sandbox`` with every read of
``Module:<X>/data.json`` (and Worship's, which Module:Worlds reads) pointed at ``Module:<X>/sandbox/data.json``,
which holds this branch's data page. Dry by default: prints each title, its size, and whether it exists.
"""

from __future__ import annotations

import argparse
import importlib
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))

from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402

#: Each module's subject, the subject class that writes its data page, and the other data pages it reads.
MODULES = {
    "Talent": ("talent", []), "Worlds": ("worlds", ["Worship"]), "Skilling": ("skilling", []),
    "Killroy": ("killroy", []), "Laboratory": ("laboratory", []), "Caverns": ("caverns.page", []),
    "PostOffice": ("post_office", []), "Worship": ("worship", []), "NPC": ("npc", []),
}
SUMMARY = "Sandbox: draft module and data for review"


def payload(source: Source, module: str) -> dict:
    if module == "npc":
        from idleonwikibot.subjects.npc import npc_data  # noqa: PLC0415 - a data-page builder, not a subject
        return json.loads(npc_data(source, "1.22").text)
    mod = importlib.import_module(f"idleonwikibot.subjects.{module}")
    cls = next(v for v in vars(mod).values() if isinstance(v, type) and v.__module__ == mod.__name__
               and hasattr(v, "payload") and hasattr(v, "wiki_name"))
    return cls(source, "1.22").payload()


def sandboxed(text: str, name: str, reads: list[str]) -> str:
    for one in [name, *reads]:
        text = re.sub(rf"(['\"])Module:{one}/data\.json\1", rf"\1Module:{one}/sandbox/data.json\1", text)
        text = re.sub(rf"\b(T\.(?:subject|rows|values|notes_of|declared)\()(['\"]){one}\2", rf"\1\2{one}/sandbox\2", text)
    return text


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--go", action="store_true")
    args = parser.parse_args()
    wiki = Wiki(DEFAULT_API)
    source = Source.for_version(Version("1.22", ROOT / "generated" / "sections"))
    pages: dict[str, str] = {}
    box = HERE / "drafts" / "Template_NPCInfobox_Box.draft"
    pages["Template:NPCInfobox/Box/sandbox"] = box.read_text(encoding="utf-8").replace("{{#invoke:NPC|", "{{#invoke:NPC/sandbox|")
    for name, (module, reads) in MODULES.items():
        draft = HERE / "drafts" / f"Module_{name}.draft"
        if draft.exists():
            pages[f"Module:{name}/sandbox"] = sandboxed(draft.read_text(encoding="utf-8"), name, reads)
        pages[f"Module:{name}/sandbox/data.json"] = json.dumps(payload(source, module), ensure_ascii=False, indent=1)
    exists = wiki._call({"action": "query", "titles": "|".join(pages), "prop": "revisions", "rvprop": "user",
                         "format": "json"})["query"]["pages"]
    found = {one["title"]: one for one in exists.values()}
    for title, text in pages.items():
        one = found.get(title, {})
        state = "new" if "missing" in one else f"replaces the page by {one['revisions'][0]['user']}"
        print(f"{title}: {len(text):,} bytes, {state}")
    if not args.go:
        return 0
    wiki.log_in(*upload.credentials(None, None))
    for title, text in pages.items():
        wiki.edit(title, text, SUMMARY)
        print(f"saved {title}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
