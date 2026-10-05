"""Publish the talent cards: the stylesheet, Module:GameTable, Module:Talent, then Template:TalentTable.

Each page is saved only on the revision its draft was built on, and only where
the live text is still the base the draft changes (the copy under `wiki/` on
`main`). The chain stops at the first page that fails. Afterwards every page
calling `Template:TalentTable` is purged and parsed, and the counts reported.
Without --write it prints the plan and writes nothing.

    python .claude/scratch/W37/publish.py [--write]
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
#: Where the live text a draft is built on was read, for a page another change
#: saved after `main`'s copy: the draft is rebuilt on that revision.
REBASED = {"Module:GameTable": HERE / "Module_GameTable_102614.lua"}
#: Title, local draft, the revision the draft is built on, edit summary.
PAGES = [
    ("Template:GameTable/styles.css", "Template_GameTable_styles.css", 101412,
     "Five cards to a row where a table asks for five (talent tabs); a narrow five-across card wraps its head"),
    ("Module:GameTable", "Module_GameTable.lua", 102614,
     "across takes any count of cards per row; three draws as before"),
    ("Module:Talent", "Module_Talent.lua", 101359,
     "tab: a talent tab as cards, with values per level, max level and sources from the game, and pictures"),
    ("Template:TalentTable", "Template_TalentTable.wiki", 95071,
     "Talent tabs drawn as cards through Module:Talent's tab; same parameters"),
]


def norm(text: str) -> str:
    return text.replace("\r\n", "\n").rstrip("\n")


def revision(w: Wiki, title: str) -> tuple[int, str]:
    got = w.revisions([title])[title]
    assert got is not None, title
    return got.revid, got.user


def check(w: Wiki) -> list[tuple[str, str, str]]:
    ready = []
    for title, name, base, summary in PAGES:
        revid, user = revision(w, title)
        live = norm(w.read(title) or "")
        main = norm(REBASED[title].read_text(encoding="utf-8")) if title in REBASED else norm(
            subprocess.run(["git", "show", f"main:wiki/{name}"], capture_output=True, text=True,
                           encoding="utf-8", cwd=ROOT, check=True).stdout)
        draft = (ROOT / "wiki" / name).read_text(encoding="utf-8")
        if revid != base or live != main:
            raise SystemExit(f"{title} moved: revid {revid} by {user}, built on {base}")
        print(f"{title}: revid {revid} by {user}; {len(norm(draft)):,} characters to save")
        ready.append((title, draft, summary))
    return ready


def after(w: Wiki) -> None:
    pages = sorted(w.embedded_in("Template:TalentTable"))
    purged = w.purge(pages)
    counts = {"errors": 0, "leaked": 0, "cards": 0, "blocks": 0}
    for title in pages:
        text = w._call({"action": "parse", "page": title, "prop": "text", "disablelimitreport": "1"})["parse"]["text"]["*"]
        body = re.sub(r"<style.*?</style>", "", text, flags=re.S)
        errors = text.count('class="error"') + text.count("scribunto-error")
        leaked = body.count("{{") + body.count("}}")
        counts["errors"] += errors
        counts["leaked"] += leaked
        counts["cards"] += text.count('class="gt-item')
        counts["blocks"] += text.count("GenericChild")
        print(f"  {title:55} cards {text.count('class=\"gt-item'):3} blocks {text.count('GenericChild'):3}"
              f"{'  ERRORS ' + str(errors) if errors else ''}{'  LEAKED ' + str(leaked) if leaked else ''}")
    print(f"purged {purged} of {len(pages)}; {counts}")


def main() -> int:
    w = Wiki(DEFAULT_API)
    ready = check(w)
    if "--write" not in sys.argv:
        print("plan only")
        return 0
    w.log_in(*upload.credentials(None, None))
    for (title, draft, summary), (_, _, base, _) in zip(ready, PAGES, strict=True):
        if revision(w, title)[0] != base:
            raise SystemExit(f"{title} moved since it was read; nothing further is written")
        w.edit(title, draft, summary)
        saved = w.read(title) or ""
        if norm(saved) != norm(draft):
            raise SystemExit(f"{title} saved text differs from the draft; nothing further is written")
        print(f"wrote {title}: revid {revision(w, title)[0]}")
    after(w)
    return 0


if __name__ == "__main__":
    sys.exit(main())
