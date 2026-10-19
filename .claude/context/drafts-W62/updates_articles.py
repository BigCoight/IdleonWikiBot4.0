"""The update line, article step: one call under each auto-updated article's intro.

    python updates_articles.py [--go]

Built on each live page: the call goes before the first heading, which must
occur once; the revision must not move between reading and saving. Then purge
and scan each render.
"""

from __future__ import annotations

import re
import sys

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

ARTICLES = {"Pet Mart": "PetMart", "Pet Mart/History": "PetMart", "Tournament": "Tournament",
            "Tournament/Raids": "Tournament", "Tournament/Leaderboards": "Leaderboards"}


def last(wiki: Wiki, title: str) -> dict:
    got = wiki._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
    return dict(next(iter(got["query"]["pages"].values()))["revisions"][0])


def main(go: bool) -> None:
    wiki = Wiki(DEFAULT_API)
    planned = []
    for title, subject in ARTICLES.items():
        base, live = last(wiki, title), wiki.read(title)
        heading = re.search(r"^==[^=\n]+==\s*$", live, re.M)
        assert heading and live.count(heading.group(0)) == 1, title
        assert "Update Schedule" not in live, f"{title} already has the line"
        call = f"{{{{#invoke:Update Schedule|line|subject={subject}}}}}\n\n"
        new = live[: heading.start()] + call + live[heading.start():]
        planned.append((title, new, base["revid"]))
        print(f"{title}: rev {base['revid']} by {base['user']}; before {heading.group(0).strip()} add {call.strip()}")
    if not go:
        return
    wiki.log_in(*upload.credentials(None, None))
    for title, text, base in planned:
        if last(wiki, title)["revid"] != base:
            raise SystemExit(f"{title} moved")
        wiki.edit(title, text, "How often this page's server readings are taken, the newest and the next")
    wiki._call({"action": "purge", "titles": "|".join(ARTICLES)}, post=True)
    for title in ARTICLES:
        html = wiki.rendered(title)
        print(title, {"errors": html.count('class="error"') + html.count("scribunto-error"),
                      "lines": html.count("update-schedule"), "leaked": html.count("{{"), "pre": html.count("<pre")})


if __name__ == "__main__":
    main("--go" in sys.argv)
