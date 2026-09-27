"""Every edit this sweep made is documentation, so the emitted half must be
byte-identical to what git holds."""

from __future__ import annotations

import pathlib
import subprocess

changed = subprocess.run(
    ["git", "diff", "--name-only", "--", "wiki/"],
    capture_output=True, text=True, check=True,
).stdout.split()

bad = 0
for rel in changed:
    path = pathlib.Path(rel)
    if path.suffix == ".lua":
        continue
    old = subprocess.run(
        ["git", "show", f"HEAD:{rel}"], capture_output=True, text=True, check=True,
    ).stdout
    new = path.read_text(encoding="utf-8")

    def emitted(text: str) -> str:
        at = text.find("</noinclude>")
        return text[at:] if at >= 0 else text

    if emitted(old) != emitted(new):
        bad += 1
        print(f"CHANGED BEYOND THE DOC: {rel}")
print(f"{len(changed)} changed file(s), {bad} with a changed body")
