"""Build one subject's data page, draft its calls and run its migration check, saving nothing.

    python .claude/scratch/subject_check.py SUBJECT SCRATCH

SUBJECT names a module under core/wiki/subjects/ and a swap_<subject>.py
config beside this script, which defines BUILDER (the builder's name), MODULE
(its Module: title), CALLS (the draft calls) and SWAP (its config's filename).
The data page, drafts and notes page land in SCRATCH and wiki/.
"""

from __future__ import annotations

import importlib
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402

SECTIONS = ROOT / "generated" / "sections"


def main() -> None:
    subject, scratch = sys.argv[1], pathlib.Path(sys.argv[2])
    config = importlib.import_module(f"swap_{subject}_config")
    builder = getattr(importlib.import_module(f"idleonwikibot.core.wiki.subjects.{subject}"), config.BUILDER)
    page = builder(Source.for_version(Version("1.22", SECTIONS)), "1.22")
    data = scratch / page.filename
    data.write_text(page.text, encoding="utf-8", newline="\n")
    print(f"{page.title}: {len(page.text.encode()):,} bytes")
    empty = scratch / "empty_notes.wiki"
    empty.write_text('{| class="wikitable sortable"\n! Table !! Row !! Note\n|}\n', encoding="utf-8")
    drafts = scratch / f"{subject}_draft.json"
    lua = ROOT / "wiki" / (config.MODULE.replace(":", "_") + ".lua")
    subprocess.run([sys.executable, str(scratch / "draft_any.py"), config.MODULE, str(lua), str(data),
                    str(empty), str(drafts), *config.CALLS], check=True)
    # Further arguments (--go) pass to the swap.
    subprocess.run([sys.executable, str(HERE / f"swap_{subject}.py"), str(data), str(drafts), *sys.argv[3:]],
                   check=True)


if __name__ == "__main__":
    main()
