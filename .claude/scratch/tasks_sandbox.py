"""The batch 3 sandbox: each Tasks page's live tables beside the calls that replace them.

One section per Tasks page: the live page's tables as they are (left) and the
same page as the migration would leave it (right), so every table is compared
in place.

    python .claude/scratch/tasks_sandbox.py DATA.json OUT.wiki
"""

from __future__ import annotations

import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from tasks_migrate import unlocks_page, world_page  # noqa: E402
from tasks_notes_build import WORLDS  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402


def main() -> None:
    data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    w = Wiki(DEFAULT_API)
    out = ["Each Tasks page as it is today (left) beside the same page drawn from "
           "[[Module:Tasks/data.json]] and [[Data:Tasks Notes]] (right).", ""]
    jobs = [(f"Tasks/{WORLDS[world['world']]}", world) for world in data["worlds"]] + [("Tasks/Unlocks", None)]
    for title, world in jobs:
        live = w.read(title) or ""
        new = world_page(live, world)[0] if world else unlocks_page(live)[0]
        out += [
            f"== [[{title}]] ==",
            '{| style="width:100%"',
            '! style="width:50%" | Live !! New',
            "|-",
            '| style="vertical-align:top" |',
            live,
            '| style="vertical-align:top" |',
            new,
            "|}",
            "",
        ]
    pathlib.Path(sys.argv[2]).write_text("\n".join(out), encoding="utf-8")
    print(f"{len(jobs)} pages, {len(chr(10).join(out)):,} bytes")


if __name__ == "__main__":
    main()
