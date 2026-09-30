"""Create the four Help:Bot Data pages and add one paragraph to Help:Editing.

The pages are created only if they do not exist. Help:Editing is built on the
live text, the target asserted to occur once, and the revision guarded.

    python .claude/scratch/w5_write_help.py         # plan and diffs, writes nothing
    python .claude/scratch/w5_write_help.py --go    # write, then check the live pages
"""

from __future__ import annotations

import difflib
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
NEW = {
    "Help:Bot Data": "Help_Bot_Data.wiki",
    "Help:Bot Data/Notes": "Help_Bot_Data_Notes.wiki",
    "Help:Bot Data/Sources": "Help_Bot_Data_Sources.wiki",
    "Help:Bot Data/Tables": "Help_Bot_Data_Tables.wiki",
}
SUMMARY = "Help pages for the tables, notes and sources the bot writes"
EDITING = "Help:Editing"
EDITING_SUMMARY = "Link the help pages for tables drawn from game data"
ANCHOR = "Other things are done manually.\n"
PARAGRAPH = (
    "\n'''Tables drawn from game data.''' A bot writes many tables on this wiki "
    "from the game's files. [[Help:Bot Data]] says which pages the bot writes "
    "and which are yours. It also says how to add a note and how to correct an "
    "item's source.\n"
)
DIFF_FILE = ROOT / ".claude" / "scratch" / "w5_help_editing.diff"

wiki = Wiki(DEFAULT_API)


def latest(title: str) -> dict:
    got = wiki._call({"action": "query", "prop": "revisions", "titles": title,
                      "rvprop": "ids|user|timestamp"})
    page = next(iter(got["query"]["pages"].values()))
    return page["revisions"][0] if "revisions" in page else {}


def scan(html: str) -> list[str]:
    return [w for w in ('class="error"', "scribunto-error", "BAD NUMBER", "1 in INF")
            if w in html]


def render(text: str, title: str) -> str:
    got = wiki._call({"action": "parse", "text": text, "title": title,
                      "prop": "text", "contentmodel": "wikitext",
                      "disablelimitreport": "1"}, post=True)
    return got["parse"]["text"]["*"]


def main() -> None:
    go = "--go" in sys.argv
    texts = {t: (ROOT / "wiki" / f).read_text(encoding="utf-8") for t, f in NEW.items()}
    for title, text in texts.items():
        exists = wiki.read(title) is not None
        print(f"NEW  {title}: {len(text.encode()):,} bytes, exists on wiki: {exists}")
        if exists:
            raise SystemExit(f"{title} already exists; nothing is written")
    base = latest(EDITING)
    live = wiki.read(EDITING) or ""
    if live.count(ANCHOR) != 1:
        raise SystemExit(f"{EDITING}: anchor occurs {live.count(ANCHOR)} times")
    new = live.replace(ANCHOR, ANCHOR + PARAGRAPH, 1)
    diff = "".join(difflib.unified_diff(
        live.splitlines(True), new.splitlines(True), EDITING + " (live)", EDITING + " (new)"))
    DIFF_FILE.write_text(diff, encoding="utf-8")
    print(f"EDIT {EDITING}: revision {base['revid']} by {base['user']} at {base['timestamp']}")
    print(diff)
    print("render errors on the patched Help:Editing:", scan(render(new, EDITING)))
    if not go:
        print("nothing written. Pass --go.")
        return
    wiki.log_in(*upload.credentials(None, None))
    print("logged in as", wiki.account)
    for title, text in texts.items():
        answer = wiki._call({"action": "edit", "title": title, "text": text,
                             "summary": SUMMARY, "bot": "1", "createonly": "1",
                             "token": wiki._token}, post=True)
        print(title, answer.get("edit", {}).get("result"))
    if latest(EDITING).get("revid") != base["revid"]:
        raise SystemExit(f"{EDITING} moved; not edited")
    wiki.edit(EDITING, new, EDITING_SUMMARY)
    print(EDITING, "saved")
    for title in [*NEW, EDITING]:
        got = wiki._call({"action": "parse", "page": title, "prop": "text|links",
                          "disablelimitreport": "1"})
        html = got["parse"]["text"]["*"]
        red = len(re.findall(r'class="new"', html))
        print(f"{title}: {len(html):,} bytes, errors {scan(html)}, red links {red}")


if __name__ == "__main__":
    main()
