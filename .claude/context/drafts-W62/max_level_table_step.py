"""The max-level table: Module:Max Level gains `table`, Divinity's data names its sources' pictures, and
the sandbox shows the table under the Blessings paragraph.

    python max_level_table_step.py <Divinity-data.json> [--go]

Each page is built on its live text and saved only if its revision has not moved;
the data page only if, parsed, it differs from live in `max_levels` alone.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

HERE = Path(__file__).parent
MODULE, DATA, ARTICLE = "Module:Max Level", "Module:Divinity/data.json", "Divinity"
SANDBOX = "User:BigCoight/sandbox/Max Level/Divinity"
OLD = "They have a base max level of 100, which may be raised via [[Coral Kid]]."
NEW = ("They have a base max level of {{#invoke:Max Level|base|subject=Divinity|name=blessing}}; "
       "what raises it:\n{{#invoke:Max Level|table|subject=Divinity|name=blessing|caption=Blessing Max Level}}")


def revid(wiki: Wiki, title: str) -> int:
    got = wiki._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids", "rvlimit": "1"})
    return int(next(iter(got["query"]["pages"].values()))["revisions"][0]["revid"])


def scan(html: str) -> dict[str, int]:
    return {"errors": html.count('class="error"') + html.count("scribunto-error"), "leaked": html.count("{{"),
            "redlinks": html.count('class="new"'), "bad number": html.count("BAD NUMBER"),
            "boxes capped at 100": html.count('data-calculator-max="100"')}


def floats(value: object) -> object:
    """A parsed page with every number a float: the wiki writes a large float back as a whole number."""
    if isinstance(value, dict):
        return {k: floats(v) for k, v in value.items()}
    if isinstance(value, list):
        return [floats(one) for one in value]
    if isinstance(value, int | float) and not isinstance(value, bool):
        return float(value)
    return value


def main(data: str, go: bool) -> None:
    wiki = Wiki(DEFAULT_API)
    module = (HERE / "Module_Max_Level.lua").read_text(encoding="utf-8")
    text = Path(data).read_text(encoding="utf-8")
    live, new = json.loads(wiki.read(DATA)), json.loads(text)
    same = floats({k: v for k, v in live["_tables"].items() if k != "max_levels"})
    assert same == floats({k: v for k, v in new["_tables"].items() if k != "max_levels"}), "data differs beyond max_levels"
    bases = {MODULE: revid(wiki, MODULE), DATA: revid(wiki, DATA)}
    article = wiki.read(ARTICLE)
    assert article.count(OLD) == 1
    start = article.index("'''Blessings''' are account-wide")
    paragraph = article[start: article.index(OLD) + len(OLD)].replace(OLD, NEW)
    print("bases", bases)
    if not go:
        return
    wiki.log_in(*upload.credentials(None, None))
    for title, page, summary in ((MODULE, module, "Max Level: the sources as a table, with the base and the max"),
                                 (DATA, text, "Divinity: pictures of the blessings' max level sources")):
        if revid(wiki, title) != bases[title]:
            raise SystemExit(f"{title} moved")
        wiki.edit(title, page, summary)
        print("saved", title)
    wiki.edit(SANDBOX, paragraph + "\n\n{{#invoke:Divinity|divines}}", "Max Level draft: table")
    wiki._call({"action": "purge", "titles": ARTICLE}, post=True)
    print(SANDBOX, scan(wiki.rendered(SANDBOX)))
    print(ARTICLE, scan(wiki.rendered(ARTICLE)))


if __name__ == "__main__":
    main(sys.argv[1], "--go" in sys.argv)
