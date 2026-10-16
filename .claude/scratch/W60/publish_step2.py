"""Step 2 of the change: the live modules, the module's doc, the notes page's column list and the two articles.

    python .claude/scratch/W60/publish_step2.py <pages dir> [--go]

Every page is rebuilt from its live text with replacements that must occur once; a page whose
revision is not the one it was built on stops the run. Without --go it prints each diff size only.
"""

from __future__ import annotations

import sys

sys.path.insert(0, ".")

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

PAGES = sys.argv[1]
GO = "--go" in sys.argv
BUILT_ON = {"Module:Sneaking": 104131, "Module:PetMart": 104398, "Gem Shop": 103539, "Tasks/Blunder Hills": 103585}
LOCAL = {"Module:Sneaking": "Module_Sneaking.lua", "Module:PetMart": "Module_PetMart.lua",
         "Module:PetMart/doc": "Module_PetMart_doc.wiki", "Data:Sneaking Notes": "Data_Sneaking_Notes.wiki"}


def text(name: str) -> str:
    return open(f"{PAGES}/{name}", encoding="utf8", newline="").read().replace("\r\n", "\n")


def revision(wiki: Wiki, title: str) -> dict:  # type: ignore[type-arg]
    got = wiki._call({"action": "query", "format": "json", "prop": "revisions", "titles": title,
                      "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values()))["revisions"][0]  # type: ignore[no-any-return]


def once(live: str, old: str, new: str) -> str:
    assert live.count(old) == 1, old
    return live.replace(old, new, 1)


def main() -> None:
    wiki = Wiki(DEFAULT_API)
    wiki.log_in(*upload.credentials(None, None))
    live = {t: (wiki.read(t) or "").replace("\r\n", "\n") for t in
            ("Module:Sneaking", "Module:PetMart", "Module:PetMart/doc", "Data:Sneaking Notes", "Gem Shop", "Tasks/Blunder Hills")}
    for title, built in BUILT_ON.items():
        now = revision(wiki, title)
        print(f"{title}: revid {now['revid']} by {now['user']}{'' if now['revid'] == built else ' MOVED'}")
        if now["revid"] != built:
            raise SystemExit(f"{title} moved")
    new = {
        "Module:Sneaking": open(".claude/scratch/W60/Module_Sneaking.draft.lua", encoding="utf8", newline="").read().replace("\r\n", "\n"),
        "Module:PetMart": text("Module_PetMart.lua"),
        "Module:PetMart/doc": once(
            live["Module:PetMart/doc"], "|-\n| value ||",
            "|-\n| bundles || <code><nowiki>{{#invoke:PetMart|bundles}}</nowiki></code>\n|-\n| value ||"),
        "Data:Sneaking Notes": once(
            live["Data:Sneaking Notes"],
            "columns <code>upgrade</code>, <code>bonus</code>, <code>cost</code>",
            "columns <code>upgrade</code>, <code>requires</code>, <code>bonus</code>, <code>cost</code>"),
        "Gem Shop": text("Gem_Shop.wiki"),
        "Tasks/Blunder Hills": text("Tasks_Blunder_Hills.wiki"),
    }
    summaries = {
        "Module:Sneaking": "Upgrades: headings by when they open (from the start, Sneak Mastery rank, Pillar Coral level), each card names what it needs",
        "Module:PetMart": "Added the bundles table",
        "Module:PetMart/doc": "Added the bundles table",
        "Data:Sneaking Notes": "Upgrades table: Requires column",
        "Gem Shop": "Added Pet Mart Bundles",
        "Tasks/Blunder Hills": "Added the Pack Mule Crafter Guide",
    }
    for title in new:
        print(f"{title}: {len(live[title])} -> {len(new[title])}")
    if not GO:
        return
    for title, body in new.items():
        if title in BUILT_ON and revision(wiki, title)["revid"] != BUILT_ON[title]:
            raise SystemExit(f"{title} moved")
        wiki.edit(title, body, summaries[title])
        saved = (wiki.read(title) or "").replace("\r\n", "\n")
        assert saved.strip() == body.strip(), title
        if title in LOCAL:
            open(f"wiki/{LOCAL[title]}", "w", encoding="utf8", newline="").write(saved)
        print("  saved", title, len(saved))
    for title in ("Module:Sneaking", "Module:PetMart"):
        users = wiki.embedded_in(title)
        print(title, "transcluded by", len(users))
        wiki.purge(users + ["Gem Shop", "Tasks/Blunder Hills", "Sneaking", "Pet Mart"])


if __name__ == "__main__":
    main()
