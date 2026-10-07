"""Read-only: each article of a saved baseline parsed now and compared with it.

    python .claude/scratch/W34/recompare.py <baseline.json>

The articles are purged first; one that differs is parsed again after the rest,
a parse just after a purge sometimes being the old render. Each difference's
first changed pieces are printed.
"""
import difflib
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

w = Wiki(DEFAULT_API)
saved = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))


def html(title: str) -> str:
    text = w._call({"action": "parse", "page": title, "prop": "text", "disablelimitreport": "1"}, post=True)
    return re.sub(r"<!--.*?-->", "", text["parse"]["text"]["*"], flags=re.S).strip()


print("purged", w.purge(list(saved)), flush=True)
differing = []
for title, before in saved.items():
    if html(title) != before:
        differing.append(title)
print(f"{len(saved) - len(differing)} of {len(saved)} the same on the first parse", flush=True)
time.sleep(30)
for title in differing:
    after = html(title)
    errors = len(re.findall(r'<[a-z]+[^>]*class="error"|scribunto-error', after))
    if after == saved[title]:
        print(f"  {title}: same HTML (on the second parse)", flush=True)
        continue
    diff = [line for line in difflib.unified_diff(re.split(r"(?<=>)", saved[title]), re.split(r"(?<=>)", after),
                                                  lineterm="", n=0)
            if line[:1] in "+-" and not line.startswith(("+++", "---"))]
    print(f"  {title}: HTML DIFFERS, {len(diff)} pieces; errors {errors}", flush=True)
    for line in diff[:4]:
        print("     ", line[:160].replace("\n", " "), flush=True)
