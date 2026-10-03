"""For each page, if the live text moved past the text a change was built on,
merges the change onto the live text (git merge-file) and reports who moved
it and whether the merge was clean. Writes nothing to the wiki.

    rebase_on_live.py <base ref> <Module name>...
"""

import subprocess
import sys
import tempfile
from pathlib import Path

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

ROOT = Path(__file__).resolve().parents[3]
ref, modules = sys.argv[1], sys.argv[2:]
w = Wiki(DEFAULT_API)
for module in modules:
    title, path = f"Module:{module}", ROOT / "wiki" / f"Module_{module}.lua"
    base = subprocess.run(["git", "-C", str(ROOT), "show", f"{ref}:wiki/Module_{module}.lua"], capture_output=True,
                          text=True, encoding="utf-8").stdout
    live = w.read(title)
    got = w._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids|user|timestamp|comment",
                   "rvlimit": "1"})
    last = next(iter(got["query"]["pages"].values()))["revisions"][0]
    if live.strip() == base.strip():
        print(f"{title}: unchanged at {last['revid']}")
        continue
    with tempfile.TemporaryDirectory() as tmp:
        b, l = Path(tmp) / "base.lua", Path(tmp) / "live.lua"
        b.write_text(base, encoding="utf-8", newline="\n")
        l.write_text(live, encoding="utf-8", newline="\n")
        (Path(tmp) / "live_copy.lua").write_text(live, encoding="utf-8", newline="\n")
        merged = subprocess.run(["git", "merge-file", "-p", str(path), str(b), str(l)], capture_output=True,
                                text=True, encoding="utf-8")
        status = "clean" if merged.returncode == 0 else f"{merged.returncode} conflicts"
        print(f"{title}: moved to {last['revid']} by {last['user']} ({last['comment'][:90]}); merge {status}")
        if merged.returncode == 0:
            path.write_text(merged.stdout, encoding="utf-8", newline="\n")
            (ROOT / ".claude" / "scratch" / "W19" / f"live_{module}.lua").write_text(live, encoding="utf-8",
                                                                                      newline="\n")
