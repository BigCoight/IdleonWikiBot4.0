"""Read named code facts from build 1.22 and merge their records into its _customblocks section.

For development between full `extract --facts-only` runs, which read every fact.

    python .claude/scratch/facts_merge.py GAME.js NAME [NAME ...]
"""

from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from idleonwikibot.core.extract.facts import read_facts  # noqa: E402
from idleonwikibot.core.extract.facts_pass import FACTS  # noqa: E402
from idleonwikibot.core.extract.locate import parse  # noqa: E402

SECTION = ROOT / "generated" / "sections" / "1.22" / "_customblocks.json"


def main() -> None:
    source = pathlib.Path(sys.argv[1]).read_bytes()
    wanted = [fact for fact in FACTS if fact.name in sys.argv[2:]]
    records, refused = read_facts(parse(source), source, tuple(wanted))
    if refused:
        raise SystemExit(f"refused: {refused}")
    section = json.loads(SECTION.read_text(encoding="utf-8"))
    section.update(records)
    SECTION.write_text(json.dumps(section, indent=1, ensure_ascii=False), encoding="utf-8")
    print("merged", sorted(records))


if __name__ == "__main__":
    main()
