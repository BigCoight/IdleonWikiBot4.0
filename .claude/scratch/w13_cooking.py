"""Cooking's Unlocking Recipes and Ribbon Multipliers drawn from game data.

    python .claude/scratch/w13_cooking.py SECTIONS [--sandbox] [--go]

Dry by default. Builds Module:Cooking/data.json on 1.22 from SECTIONS and
guards it against the live page (new: `spices`, `recipes`, `ribbons`,
`ribbonBonuses`). Builds on the live pages:

- Module:Cooking: `p.recipes` and `p.ribbons` added.
- Cooking: the Unlocking Recipes HTML table becomes `{{#invoke:Cooking|recipes}}`
  and the Ribbon Multipliers table `{{#invoke:Cooking|ribbons}}`. Each span
  must be exactly one table.

Renders the drafts and prints the diffs and counts. `--modules` saves the data and module pages first (nothing calls the new
functions yet), so the sandbox draws live calls. `--sandbox` saves the
live tables beside the drafts on User:<account>/sandbox/Cooking. `--go`
publishes, revision-guarded, and purges Cooking.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from w13_common import diff, publish, render, replace_once, revision  # noqa: E402, I001
from draft_module import Draft  # noqa: E402

from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.core.wiki.subjects.cooking import cooking_data  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402

MODULE, DATA, ARTICLE = "Module:Cooking", "Module:Cooking/data.json", "Cooking"
BLOCK = HERE / "w13" / "cooking_tables.lua"
SUMMARY = "Cooking: Unlocking Recipes and Ribbon Multipliers drawn from game data"
NEW = {"spices", "recipes", "ribbons", "ribbonBonuses"}
RECIPES = ("<table class='wikitable mw-collapsible mw-uncollapsed'>", "</table>")
RIBBONS = ("{|class='wikitable mw-collapsible mw-collapsed' \n|+Ribbon Multipliers By Rank", "\n|}")


def span(text: str, start: str, end: str) -> tuple[int, int]:
    at = text.find(start)
    assert at >= 0 and text.find(start, at + 1) < 0, f"{start[:40]!r} is not there once"
    stop = text.find(end, at) + len(end)
    return at, stop


def main() -> None:
    sections = Path(sys.argv[1])
    w = Wiki(DEFAULT_API)
    page = cooking_data(Source.for_version(Version("1.22", sections)), "1.22")
    live_data, new_data = json.loads(w.read(DATA) or "{}"), json.loads(page.text)
    assert set(new_data) - set(live_data) <= NEW and set(live_data) <= set(new_data),         set(new_data) ^ set(live_data)
    for key in set(live_data) - {"_generated"} - NEW:
        assert live_data[key] == new_data[key], f"{key} differs"
    print(f"{DATA}: {len(new_data['recipes'])} meals with recipes, {len(new_data['ribbons'])} ribbon ranks, "
          f"{len(new_data['spices'])} spices; nothing else moves")
    bases = {title: revision(w, title) for title in (DATA, MODULE, ARTICLE)}
    for title, base in bases.items():
        print(f"{title}: revid {base['revid']}, last editor {base['user']}")
    live = {title: w.read(title) or "" for title in (MODULE, ARTICLE)}
    article = live[ARTICLE]
    spans = {"recipes": span(article, *RECIPES), "ribbons": span(article, *RIBBONS)}
    for name, (start, end) in spans.items():
        piece = article[start:end]
        assert piece.count("<table") + piece.count("{|") == 1, f"{name}: more than one table"
    head = replace_once(live[MODULE], "-- p.meals   every meal: name, bonus per level, flavour text",
                        "-- p.meals   every meal: name, bonus per level, flavour text\n"
                        "-- p.recipes every meal a table can unlock: three best spice combinations\n"
                        "-- p.ribbons every ribbon rank: multiplier, alone and with each bonus")
    at = head.rfind("return p")
    new_article = article
    for name, (start, end) in sorted(spans.items(), key=lambda pair: -pair[1][0]):
        new_article = new_article[:start] + "{{#invoke:Cooking|" + name + "}}" + new_article[end:]
    new = {MODULE: head[:at] + BLOCK.read_text(encoding="utf-8"), ARTICLE: new_article}
    # Once the module holds its new functions (a --modules run), it is kept as it is.
    if "function p.ribbons(" in live[MODULE]:
        new[MODULE] = live[MODULE]
    for title, text in new.items():
        diff(title, live[title], text) if title == MODULE else print(
            f"{ARTICLE}: two tables become calls ({len(article) - len(new_article):,} bytes fewer)")
    w.log_in(*upload.credentials(None, None))
    draft = Draft(w, MODULE, new[MODULE], page.text)
    drawn = {}
    for name in spans:
        drawn[name] = draft.expand("{{#invoke:Cooking|" + name + "}}")
        (HERE / "w13" / f"cooking_{name}.wiki").write_text(drawn[name], encoding="utf-8")
        print("{{#invoke:Cooking|" + name + "}}", render(w, drawn[name], ARTICLE))
    if "--modules" in sys.argv:
        # The module gains p.recipes and p.ribbons, which nothing calls yet.
        publish(w, {DATA: page.text, MODULE: new[MODULE]}, bases, SUMMARY + " (module and data only; the article is unchanged)")
        drawn = {name: "{{#invoke:Cooking|" + name + "}}" for name in spans}
    if "--sandbox" in sys.argv:
        user = w._call({"action": "query", "format": "json", "meta": "userinfo"})["query"]["userinfo"]["name"]
        title = f"User:{user}/sandbox/Cooking"
        text = "Each live table (first) and its draft (second).\n"
        for name, (start, end) in spans.items():
            text += f"\n== Live: {name} ==\n" + article[start:end] + f"\n\n== Draft: {name} ==\n" + drawn[name] + "\n"
        w.edit(title, text, "W13 sandbox: Cooking's recipes and ribbons beside their drafts")
        print("sandbox saved:", title)
    if "--go" not in sys.argv:
        print("nothing published")
        return
    publish(w, {DATA: page.text, MODULE: new[MODULE], ARTICLE: new[ARTICLE]}, bases, SUMMARY)
    w._call({"action": "purge", "format": "json", "titles": ARTICLE}, post=True)
    print("purged", ARTICLE)


if __name__ == "__main__":
    main()
