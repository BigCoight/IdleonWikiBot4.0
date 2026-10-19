"""Farming's max levels: Module:Max Level for a rule with a base per row, Farming's data from 1.23,
Module:Farming's land rank rows capped by their max, and a sandbox page.

    python farming_step.py <Farming-data.json> [--go]

Dry: the land rank table drawn by the edited module on the new data (console), and
the article rendered with the new data swapped in, scanned. Go: each page built on
its live text and saved only if its revision has not moved; then the sandbox.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

HERE = Path(__file__).parent
MAX_MODULE, DATA, MODULE, ARTICLE = "Module:Max Level", "Module:Farming/data.json", "Module:Farming", "Farming"
SANDBOX = "User:BigCoight/sandbox/Max Level/Farming"
ROW = "        rows[#rows + 1] = { key = one.name, cells = {\n            image = '[[File:Land Rank Icon Rank '"
CAPPED = ("        -- A fifth-column upgrade's level box stops at its max level (the data's maxLevel).\n"
          "        rows[#rows + 1] = { key = one.name, maxLevel = one.maxLevel, cells = {\n"
          "            image = '[[File:Land Rank Icon Rank '")
CALLS = ("== Land Rank Database ==\n{{#invoke:Farming|landRanks}}\n"
         "The fifth column's upgrades have a max level; what raises it:\n"
         "{{#invoke:Max Level|table|subject=Farming|name=landRank|caption=Land Rank Fifth Column Max Level}}\n\n"
         "== Farmer's Market ==\nEach upgrade's max level is raised by:\n"
         "{{#invoke:Max Level|table|subject=Farming|name=market|caption=Market Upgrade Max Level}}\n"
         "=== Day Market ===\n{{#invoke:Farming|market|market=day}}\n"
         "=== Night Market ===\n{{#invoke:Farming|market|market=night}}\n")


def revid(wiki: Wiki, title: str) -> int:
    got = wiki._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids", "rvlimit": "1"})
    return int(next(iter(got["query"]["pages"].values()))["revisions"][0]["revid"])


def scan(html: str) -> dict[str, int]:
    return {"errors": html.count('class="error"') + html.count("scribunto-error"), "leaked": html.count("{{"),
            "redlinks": html.count('class="new"'), "bad number": html.count("BAD NUMBER"),
            "boxes capped at 46": html.count('data-calculator-max="46"'), "max-level tables": html.count("Max Level<")}


def main(data: str, go: bool) -> None:
    wiki = Wiki(DEFAULT_API)
    text = Path(data).read_text(encoding="utf-8")
    module_live = wiki.read(MODULE)
    assert module_live.count(ROW) == 1
    module_new = module_live.replace(ROW, CAPPED, 1)
    bases = {title: revid(wiki, title) for title in (MAX_MODULE, DATA, MODULE)}
    print("bases", bases)
    print("article with new data:", scan(wiki.rendered_with(ARTICLE, wiki.read(ARTICLE), DATA, text, "json")))
    print("module edit: land rank rows pass maxLevel;", len(json.loads(text)["_tables"]["max_levels"]["values"]), "max levels")
    if not go:
        return
    wiki.log_in(*upload.credentials(None, None))
    for title, page, summary in (
        (MAX_MODULE, (HERE / "Module_Max_Level.lua").read_text(encoding="utf-8"),
         "Max Level: a rule whose rows each hold their own base; the rows it reaches or leaves out"),
        (DATA, text, "Farming: market and fifth land rank column max levels raised by their sources, drawn from the game (1.23)"),
        (MODULE, module_new, "Farming: a fifth-column land rank upgrade's level box stops at its max level"),
    ):
        if revid(wiki, title) != bases[title]:
            raise SystemExit(f"{title} moved")
        wiki.edit(title, page, summary)
        print("saved", title)
    wiki.edit(SANDBOX, CALLS, "Max Level draft: Farming")
    wiki._call({"action": "purge", "titles": ARTICLE + "|Farming/Market"}, post=True)
    for title in (SANDBOX, ARTICLE, "Farming/Market"):
        print(title, scan(wiki.rendered(title)))


if __name__ == "__main__":
    main(sys.argv[1], "--go" in sys.argv)
