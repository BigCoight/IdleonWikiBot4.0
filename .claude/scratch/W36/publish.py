"""Publish Gaming's Fertilizer table and the bit display: one data page, a module, a template, one article line.

Each edit is built on the live text and saved on the revision read just before:

1. `Module:Gaming/data.json`: `wiki-update --only` on 1.22, which adds
   `fertilizer`, `fertilizerServer` and `shellRankFormula` and changes nothing
   else (refused otherwise);
2. `Module:Gaming`: `patch_gaming_module.py`'s replacements applied to the live
   text, which must then equal `wiki/Module_Gaming.lua`; the saved text is
   written back there;
3. `Template:Bitsdisplay`: its `<includeonly>` body, matched exactly once,
   becomes one `#invoke` of `Module:BitDisplay`;
4. `Gaming`: `{{#invoke:Gaming|fertilizer}}` under the Fertilizer section's text,
   the line it goes under matched exactly once.

Stops at the first failure. Without --upload it prints each page's change and
sends nothing.

    python .claude/scratch/W36/publish.py [--upload]
"""

from __future__ import annotations

import difflib
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PYTHON = Path("C:/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0/.venv/Scripts/python.exe")
DATA = "Module:Gaming/data.json"
NEW_KEYS = {"fertilizer", "fertilizerServer", "shellRankFormula"}

TEMPLATE = "Template:Bitsdisplay"
TEMPLATE_OLD_START = "<includeonly>"
TEMPLATE_OLD_END = "</includeonly>"
TEMPLATE_BODY = "{{#invoke:BitDisplay|main}}"

ARTICLE = "Gaming"
FERTILIZER_AT = "[[File:Gaming Fertilizer 3.png|32px]]Maximum amount of Sprouts the garden can have.\n"
FERTILIZER_CALL = "{{#invoke:Gaming|fertilizer}}\n"

SUMMARIES = {
    "Module:Gaming": "Gaming: the Fertilizer upgrades with a level box, effect and costs in bits; a box for any "
                     "Elegant Seashell rank past the table; bit prices written as the game writes them",
    TEMPLATE: "Bits written as the game writes them: one call of Module:BitDisplay, which reads the bit colours "
              "from Module:BitDisplay/bits.json",
    ARTICLE: "Fertilizer: the three upgrades with a level calculator, costs in bits",
}


def patcher():
    spec = importlib.util.spec_from_file_location("patch_gaming_module", HERE / "patch_gaming_module.py")
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def revision(w: Wiki, title: str) -> dict[str, object]:
    got = w._call({"action": "query", "format": "json", "prop": "revisions", "titles": title,
                   "rvprop": "ids|user", "rvlimit": "1"})
    found: dict[str, object] = next(iter(got["query"]["pages"].values()))["revisions"][0]
    return found


def once(text: str, old: str, new: str, title: str) -> str:
    if text.count(old) != 1:
        raise SystemExit(f"{title}: {text.count(old)} matches for {old[:60]!r}, not one")
    return text.replace(old, new, 1)


def module_text(live: str) -> str:
    """The live module with every replacement applied; it must equal the local draft."""
    p = patcher()
    text = live
    for old, new in [(p.HEADER_OLD, p.HEADER_NEW), (p.BOARDS_OLD, p.BOARDS_NEW), (p.REQUIRE_OLD, p.REQUIRE_NEW),
                     (p.COST_OLD, p.COST_NEW),
                     (p.SHELL_OLD, (HERE / "lua" / "shell_box.lua").read_text(encoding="utf-8")),
                     (p.BOG_AT, (HERE / "lua" / "fertilizer.lua").read_text(encoding="utf-8") + p.BOG_AT)]:
        text = once(text, old, new, "Module:Gaming")
    local = (ROOT / "wiki" / "Module_Gaming.lua").read_text(encoding="utf-8").replace("\r\n", "\n")
    if text.strip() != local.strip():
        raise SystemExit("Module:Gaming: the live text patched is not wiki/Module_Gaming.lua")
    return text


def template_text(live: str) -> str:
    start, end = live.find(TEMPLATE_OLD_START), live.find(TEMPLATE_OLD_END)
    if live.count(TEMPLATE_OLD_START) != 1 or live.count(TEMPLATE_OLD_END) != 1 or end < start:
        raise SystemExit(f"{TEMPLATE}: not one <includeonly> block")
    body = live[start + len(TEMPLATE_OLD_START):end]
    if "Gaming Bits - Gold.png" not in body:
        raise SystemExit(f"{TEMPLATE}: the live body is not the six-colour one this edit replaces")
    return live[: start + len(TEMPLATE_OLD_START)] + TEMPLATE_BODY + live[end:]


def show(title: str, old: str, new: str) -> None:
    print(f"== {title}")
    for line in difflib.unified_diff(old.split("\n"), new.split("\n"), lineterm="", n=1):
        if not line.startswith(("---", "+++")):
            print("  " + line[:160])


def data_page(go: bool) -> None:
    """wiki-update for the data page, refused if it would change anything beyond the new keys."""
    w = Wiki(DEFAULT_API)
    live = json.loads(w.read(DATA) or "{}")
    run = [str(PYTHON), "-m", "idleonwikibot", "wiki-update", "--version", "1.22", "--only", DATA,
           "--sections-root", str(ROOT / "generated" / "sections")]
    said = subprocess.run(run + (["--upload"] if go else []), capture_output=True, text=True, cwd=ROOT, check=False)
    print(said.stdout.strip()[-800:])
    if said.returncode != 0:
        raise SystemExit(f"wiki-update failed:\n{said.stderr[-2000:]}")
    if go:
        now = json.loads(w.read(DATA) or "{}")
        changed = {k for k in set(now) | set(live) if now.get(k) != live.get(k)} - {"_generated"}
        if changed != NEW_KEYS:
            raise SystemExit(f"{DATA}: changed {sorted(changed)}, expected {sorted(NEW_KEYS)}")
        print(f"{DATA}: {revision(w, DATA)}; changed only {sorted(changed)}")


def main() -> int:
    go = "--upload" in sys.argv
    w = Wiki(DEFAULT_API)
    pages = {}
    for title, build in (("Module:Gaming", module_text), (TEMPLATE, template_text),
                         (ARTICLE, lambda live: once(live, FERTILIZER_AT, FERTILIZER_AT + FERTILIZER_CALL, ARTICLE))):
        base = revision(w, title)
        live = (w.read(title) or "").replace("\r\n", "\n")
        pages[title] = (base, build(live))
        print(f"{title}: on {base}")
        show(title, live, pages[title][1])
    data_page(go)
    if not go:
        print("dry run: nothing sent")
        return 0
    w.log_in(*upload.credentials(None, None))
    for title, (base, text) in pages.items():
        if revision(w, title)["revid"] != base["revid"]:
            raise SystemExit(f"{title} moved since it was read")
        w.edit(title, text, SUMMARIES[title])
        print(f"saved {title}: {revision(w, title)}")
    saved = w.read("Module:Gaming") or ""
    (ROOT / "wiki" / "Module_Gaming.lua").write_text(saved.replace("\r\n", "\n") + "\n", encoding="utf-8", newline="\n")
    print("wiki/Module_Gaming.lua: the saved text written back")
    return 0


if __name__ == "__main__":
    sys.exit(main())
