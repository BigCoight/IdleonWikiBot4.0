"""Step 1 of the change, with the maintainer's go: two data pages, two draft modules, three review pages.

    python .claude/scratch/W60/publish_step1.py <pages dir> [--go]

Without --go it only checks the live revisions against the ones the pages were built on.
Each write re-reads the revision first and stops at the first failure.
"""

from __future__ import annotations

import json
import sys

sys.path.insert(0, ".")

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

PAGES = sys.argv[1]
GO = "--go" in sys.argv
BUILT_ON = {"Module:Sneaking/data.json": 104106, "Module:PetMart/data.json": 104382}


def text(name: str) -> str:
    return open(f"{PAGES}/{name}", encoding="utf8", newline="").read()


def revision(wiki: Wiki, title: str) -> dict | None:  # type: ignore[type-arg]
    got = wiki._call({"action": "query", "format": "json", "prop": "revisions", "titles": title,
                      "rvprop": "ids|user", "rvlimit": "1"})
    page = next(iter(got["query"]["pages"].values()))
    return page["revisions"][0] if "revisions" in page else None


def main() -> None:
    wiki = Wiki(DEFAULT_API)
    wiki.log_in(*upload.credentials(None, None))
    account = wiki.account.split("@")[0]
    sandbox = f"User:{account}/sandbox"
    print("account", wiki.account)
    plan: list[tuple[str, str, str, bool]] = [
        ("Module:Sneaking/data.json", text("Module_Sneaking_data.json"),
         "Upgrades: game row, prerequisite, Sneak Mastery rank and Pillar Coral level; costs of the twelve upgrades "
         "from Strange Symbols on corrected", False),
        ("Module:PetMart/data.json", text("Module_PetMart_data.json"), "Added the Pet Mart bundles table", False),
        ("Module:Sneaking/sandbox", text("Module_Sneaking.lua"), "Draft: upgrades under headings by when they open", True),
        ("Module:PetMart/sandbox", text("Module_PetMart.lua"), "Draft: Pet Mart bundles table", True),
        (f"{sandbox}/Sneaking Upgrades", "==Upgrades==\n{{#invoke:Sneaking/sandbox|upgrades}}\n", "Review draft", True),
        (f"{sandbox}/Pet Mart Bundles", "===Pet Mart Bundles===\n{{#invoke:PetMart/sandbox|bundles}}\n", "Review draft", True),
        (f"{sandbox}/Pack Mule Crafter Guide", text("guide.wiki"), "Review draft", True),
    ]
    for title, new, summary, creating in plan:
        now = revision(wiki, title)
        if creating:
            print(f"{title}: {'exists (will be rewritten)' if now else 'new'}")
        else:
            assert now is not None
            moved = now["revid"] != BUILT_ON[title]
            print(f"{title}: revid {now['revid']} by {now['user']}{' MOVED' if moved else ''}")
            if moved:
                raise SystemExit(f"{title} moved since it was read")
        if not GO:
            continue
        if now is not None and creating and title.startswith("Module:"):
            raise SystemExit(f"{title} exists; not overwritten")
        if now is not None and not creating and revision(wiki, title)["revid"] != BUILT_ON[title]:  # type: ignore[index]
            raise SystemExit(f"{title} moved")
        wiki.edit(title, new, summary)
        saved = wiki.read(title) or ""
        if title.endswith(".json"):
            assert json.loads(saved) == json.loads(new), title
        else:
            assert saved.replace("\r\n", "\n").strip() == new.replace("\r\n", "\n").strip(), title
        print("  saved", title, len(saved))


if __name__ == "__main__":
    main()
