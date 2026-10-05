"""One class page on the sandbox as it would read live: the article's own text, its talents drawn by the sandbox module.

The live article is copied with its `{{TalentTable|...}}` calls pointed at
`Module:Talent/sandbox` and its category links dropped, so the sandbox page is
filed nowhere. Created only if missing, or saved on the revision read just
before. Without --write it prints the page and writes nothing.

    python .claude/scratch/W37/sandbox_article.py Barbarian [--write]
"""

from __future__ import annotations

import re
import sys

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

PREFIX = "User:BigCoight/sandbox/Talent Cards/"
SUMMARY = "Sandbox: a class page with its talents as cards (draft; nothing live changes)"
CALL = re.compile(r"\{\{\s*TalentTable\s*\|([^{}]*)\}\}")


def main(argv: list[str]) -> int:
    article = argv[0]
    w = Wiki(DEFAULT_API)
    live = w.read(article) or ""
    calls = CALL.findall(live)
    assert calls, f"{article} calls no TalentTable"
    text = CALL.sub(lambda m: "{{#invoke:Talent/sandbox|tab|" + m.group(1) + "}}", live)
    text = re.sub(r"\[\[\s*Category\s*:[^\]]*\]\]\n?", "", text, flags=re.I)
    title = PREFIX + article
    before = w.revisions([title])[title]
    print(f"{title}: {len(calls)} calls pointed at the sandbox module; now {before}")
    print(text)
    if "--write" not in argv:
        return 0
    w.log_in(*upload.credentials(None, None))
    if w.revisions([title])[title] != before:
        raise SystemExit(f"{title} moved since it was read")
    w.edit(title, text, SUMMARY)
    print(f"wrote {title}: {w.revisions([title])[title]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
