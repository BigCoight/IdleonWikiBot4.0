"""Divinity's max-level table on the article: Module:Max Level says "no cap" and folds, then the
Blessings sentence becomes the base and the table.

    python max_level_article_step.py [--go]

Both pages are built on their live text and saved only if their revision has not
moved; the sentence replaced must occur once. Then purge and scan the article.
"""

from __future__ import annotations

import sys
from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

HERE = Path(__file__).parent
MODULE, ARTICLE = "Module:Max Level", "Divinity"
OLD = "They have a base max level of 100, which may be raised via [[Coral Kid]]."
NEW = ("They have a base max level of {{#invoke:Max Level|base|subject=Divinity|name=blessing}}; "
       "what raises it:\n{{#invoke:Max Level|table|subject=Divinity|name=blessing|caption=Blessing Max Level}}")


def revid(wiki: Wiki, title: str) -> int:
    got = wiki._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids", "rvlimit": "1"})
    return int(next(iter(got["query"]["pages"].values()))["revisions"][0]["revid"])


def main(go: bool) -> None:
    wiki = Wiki(DEFAULT_API)
    module = (HERE / "Module_Max_Level.lua").read_text(encoding="utf-8")
    article = wiki.read(ARTICLE)
    assert article.count(OLD) == 1
    bases = {MODULE: revid(wiki, MODULE), ARTICLE: revid(wiki, ARTICLE)}
    print("bases", bases)
    if not go:
        return
    wiki.log_in(*upload.credentials(None, None))
    for title, page, summary in (
        (MODULE, module, "Max Level: \"no cap\" where a source has no most; the table folds"),
        (ARTICLE, article.replace(OLD, NEW, 1), "Blessings: their max level's sources, drawn from the game"),
    ):
        if revid(wiki, title) != bases[title]:
            raise SystemExit(f"{title} moved")
        wiki.edit(title, page, summary)
        print("saved", title)
    wiki._call({"action": "purge", "titles": ARTICLE}, post=True)
    html = wiki.rendered(ARTICLE)
    print(ARTICLE, {"errors": html.count('class="error"') + html.count("scribunto-error"), "leaked": html.count("{{"),
                    "redlinks": html.count('class="new"'), "bad number": html.count("BAD NUMBER"),
                    "max-level tables": html.count("Blessing Max Level"), "no cap": html.count("no cap"),
                    "boxes capped at 100": html.count('data-calculator-max="100"')})


if __name__ == "__main__":
    main("--go" in sys.argv)
