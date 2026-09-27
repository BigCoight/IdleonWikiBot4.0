"""What this sweep took out of each file, against what the upload would change.

A page whose live text differs by much more than this sweep's own edit has
drifted from the repo some other way, and overwriting it would take that with
it.
"""

from __future__ import annotations

import pathlib
import re
import subprocess

mine = {}
for rel in subprocess.run(
    ["git", "diff", "--name-only", "--", "wiki/"],
    capture_output=True, text=True, check=True,
).stdout.split():
    old = subprocess.run(
        ["git", "show", f"HEAD:{rel}"], capture_output=True, text=True, check=True,
    ).stdout
    new = pathlib.Path(rel).read_text(encoding="utf-8")
    mine[pathlib.Path(rel).name] = len(new) - len(old)

pages = pathlib.Path("wiki/_pages.json").read_text(encoding="utf-8")
title_of = dict(re.findall(r'"([^"]+\.(?:wiki|lua))"\s*:\s*"([^"]+)"', pages))
if not title_of:
    title_of = {}

plan = {}
for line in pathlib.Path(".claude/scratch/upload_plan.txt").read_text(encoding="utf-8").splitlines():
    found = re.match(r"^(edit|create)\s+(.+?)\s+([+-]\d+)\s*$", line)
    if found:
        plan[found.group(2)] = (found.group(1), int(found.group(3)))

print(f"{'file':38} {'this sweep':>10} {'upload':>8}  page")
unexplained = []
for name, delta in sorted(mine.items()):
    stem = name.replace(".wiki", "").replace(".lua", "")
    bare = stem.split("_", 1)[1] if "_" in stem else stem
    match = [t for t in plan if t.split(":", 1)[-1].replace("/", "").replace(" ", "")
             == bare.replace("_", "").replace("/", "")]
    if not match:
        print(f"{name:38} {delta:>10} {'?':>8}  (no plan line found)")
        continue
    action, size = plan[match[0]]
    print(f"{name:38} {delta:>10} {size:>8}  {match[0]}")
    if abs(size - delta) > 200:
        unexplained.append((match[0], delta, size))

print()
print("Pages whose upload changes much more than this sweep did:")
for title, delta, size in unexplained:
    print(f"  {title}: sweep {delta:+}, upload {size:+}")
