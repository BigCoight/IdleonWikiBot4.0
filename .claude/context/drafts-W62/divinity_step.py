"""Divinity's blessing max: create Module:Max Level, send the data page built on 1.23, and a sandbox page.

    python divinity_step.py <Divinity-data.json> [--go]

Dry: the article rendered with the new data swapped in (TemplateSandbox), scanned,
and its level boxes counted with and without a cap. Go: create the module (create
only), send the data page if its revision has not moved, save the sandbox page
holding the proposed paragraph and the Divines table, and scan its render.
"""

from __future__ import annotations

import sys
from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

HERE = Path(__file__).parent
DATA, MODULE, ARTICLE = "Module:Divinity/data.json", "Module:Max Level", "Divinity"
SANDBOX = "User:BigCoight/sandbox/Max Level/Divinity"
OLD = "They have a base max level of 100, which may be raised via [[Coral Kid]]."
NEW = ("They have a base max level of {{#invoke:Max Level|base|subject=Divinity|name=blessing}}, raised by:\n"
       "{{#invoke:Max Level|sources|subject=Divinity|name=blessing}}")


def revid(wiki: Wiki, title: str) -> int:
    got = wiki._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids", "rvlimit": "1"})
    return int(next(iter(got["query"]["pages"].values()))["revisions"][0]["revid"])


def scan(html: str) -> dict[str, int]:
    return {"errors": html.count('class="error"') + html.count("scribunto-error"), "leaked": html.count("{{"),
            "pre": html.count("<pre"), "boxes capped at 100": html.count('data-calculator-max="100"'),
            "boxes": html.count('data-calculator-type="number"'),
            "to max": html.count("To Max"), "bad number": html.count("BAD NUMBER")}


def main(data: str, go: bool) -> None:
    wiki = Wiki(DEFAULT_API)
    text, base = Path(data).read_text(encoding="utf-8"), revid(wiki, DATA)
    article = wiki.read(ARTICLE)
    assert article.count(OLD) == 1
    print("live article:", scan(wiki.rendered(ARTICLE)))
    print("with new data:", scan(wiki.rendered_with(ARTICLE, article, DATA, text, "json")))
    print(f"{DATA}: rev {base}; {MODULE}: create")
    if not go:
        return
    wiki.log_in(*upload.credentials(None, None))
    if wiki.read(MODULE):
        raise SystemExit(f"{MODULE} exists")
    wiki.edit(MODULE, (HERE / "Module_Max_Level.lua").read_text(encoding="utf-8"),
              "Max Level: what raises a max level past its base, from a subject's data page")
    if revid(wiki, DATA) != base:
        raise SystemExit(f"{DATA} moved")
    wiki.edit(DATA, text, "Divinity: blessings' max level raised past 100 by its sources, drawn from the game (1.23)")
    start = article.index("'''Blessings''' are account-wide")
    paragraph = article[start: article.index(OLD) + len(OLD)].replace(OLD, NEW)
    wiki.edit(SANDBOX, paragraph + "\n\n{{#invoke:Divinity|divines}}", "Max Level draft")
    print(SANDBOX, scan(wiki.rendered(SANDBOX)))


if __name__ == "__main__":
    main(sys.argv[1], "--go" in sys.argv)
