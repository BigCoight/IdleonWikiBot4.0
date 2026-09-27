"""Which pages this sweep's files map to, and whether each is already on the
wiki.

Prints the titles to publish -- the ones already there, whose pending change is
this sweep's -- and separately the ones a run would create, which this sweep did
not ask for.
"""

from __future__ import annotations

import json
import pathlib
import re
import subprocess

title_of = {
    one["file"]: one["title"]
    for one in json.loads(pathlib.Path("wiki/_pages.json").read_text(encoding="utf-8"))
}

changed = subprocess.run(
    ["git", "diff", "--name-only", "--", "wiki/"],
    capture_output=True, text=True, check=True,
).stdout.split()

plan = {}
for line in pathlib.Path(".claude/scratch/upload_plan.txt").read_text(encoding="utf-8").splitlines():
    found = re.match(r"^(edit|create|skip)\s+(.+?)\s+([+-]\d+|--)\s*$", line)
    if found:
        plan[found.group(2)] = (found.group(1), found.group(3))

edits, creates, missing = [], [], []
for rel in changed:
    name = pathlib.Path(rel).name
    title = title_of.get(name)
    if title is None:
        missing.append(name)
        continue
    action, size = plan.get(title, ("?", "?"))
    (edits if action == "edit" else creates if action == "create" else missing).append(
        (title, name, size)
    )

print(f"ALREADY ON THE WIKI -- publish these ({len(edits)}):")
for title, name, size in sorted(edits):
    print(f"  {title:38} {size:>8}   {name}")
print()
print(f"NOT ON THE WIKI -- a run would create these ({len(creates)}):")
for title, name, size in sorted(creates):
    print(f"  {title:38} {size:>8}   {name}")
if missing:
    print()
    print("NO PLAN LINE:", missing)
