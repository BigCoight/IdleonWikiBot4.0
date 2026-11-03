"""Lists and applies what an older build keeps (:mod:`idleonwikibot.core.store.older_builds`) in the shared folder.

    python -m idleonwikibot.core.tools.older_builds             # list what would go and what would be compacted
    python -m idleonwikibot.core.tools.older_builds --remove    # remove the TypeScript and the indexes
    python -m idleonwikibot.core.tools.older_builds --compact   # compact the JSON
"""

from __future__ import annotations

import sys

from idleonwikibot import paths
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.older_builds import compact, dropped, remove, uncompacted
from idleonwikibot.core.store.rederived_cache import REDERIVED


def main(argv: list[str]) -> int:
    entries = Archive().in_build_order()
    newest = entries[-1].label if entries else None
    shared = paths.SHARED_GENERATED_ROOT
    found = dropped(shared / paths.EXPORTED_ROOT.name, REDERIVED, newest)
    plain = uncompacted(shared / paths.SECTIONS_ROOT.name, shared / paths.EXPORTED_ROOT.name, newest)
    if argv == ["--remove"]:
        print(remove(found).render())
        return 0
    if argv == ["--compact"]:
        print(f"compacted {len(plain):,} files, saved {compact(plain):,} bytes")
        return 0
    if argv:
        print("usage: older_builds [--remove | --compact]", file=sys.stderr)
        return 2
    print("\n".join(str(one) for one in found) or "nothing to remove")
    print(f"{len(plain):,} JSON files to compact, {sum(one.stat().st_size for one in plain):,} bytes plain")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
