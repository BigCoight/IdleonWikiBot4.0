"""What every W13 publish script shares: revisions, diffs, render checks, guarded saves.

Nothing here writes on its own; `publish` saves only what it is handed, and
refuses when a page moved since it was read.
"""

from __future__ import annotations

import difflib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from idleonwikibot.core.wiki.client import Wiki  # noqa: E402

#: What a render may not hold.
BAD = {
    'class="error"': 'class="error"',
    "scribunto-error": "scribunto-error",
    "<BAD NUMBER>": "BAD NUMBER",
    "1 in INF": "1 in INF",
    "leaked {{": "{{",
    "leaked }}": "}}",
    "leaked |*}}": "|*}}",
}


def revision(w: Wiki, title: str) -> dict:
    """The page's last revision: ``revid`` and ``user``; ``revid`` 0 for a missing page."""
    got = w._call({"action": "query", "format": "json", "prop": "revisions",
                   "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
    page = next(iter(got["query"]["pages"].values()))
    return page.get("revisions", [{"revid": 0, "user": ""}])[0]


def diff(title: str, old: str, new: str) -> None:
    sys.stdout.writelines(difflib.unified_diff(
        old.splitlines(True), new.splitlines(True), f"{title} (live)", f"{title} (new)", n=1))


def replace_once(text: str, old: str, new: str) -> str:
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"refused: {old[:60]!r} occurs {count} times, not once")
    return text.replace(old, new, 1)


def render(w: Wiki, wikitext: str, title: str) -> dict[str, int]:
    """Counts of what a render of ``wikitext`` as ``title`` may not hold."""
    got = w._call({"action": "parse", "format": "json", "text": wikitext, "title": title,
                   "prop": "text", "disablelimitreport": "1"}, post=True)
    html = got["parse"]["text"]["*"]
    return {name: html.count(mark) for name, mark in BAD.items()}


def publish(w: Wiki, pages: dict[str, str], bases: dict[str, dict], summary: str) -> None:
    """Save each page, refusing before the first save if any moved; sync wiki/."""
    for title, base in bases.items():
        if title in pages and revision(w, title)["revid"] != base["revid"]:
            raise SystemExit(f"{title} moved")
    local = {one["title"]: one["file"] for one in
             json.loads((ROOT / "wiki" / "_pages.json").read_text(encoding="utf-8"))}
    for title, text in pages.items():
        w.edit(title, text, summary)
        print("saved", title)
        if title in local:
            (ROOT / "wiki" / local[title]).write_text(w.read(title) or "", encoding="utf-8",
                                                      newline="\n")
            print("  synced", local[title])
