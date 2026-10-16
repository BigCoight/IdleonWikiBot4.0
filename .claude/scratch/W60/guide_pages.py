"""The Pack Mule Crafter Guide pages: a parent with the levels, and a page for each list holding its items to craft and its materials.

    python .claude/scratch/W60/guide_pages.py <module> <base title> [--go]

``module`` is PackMule or PackMule/sandbox; ``base title`` the parent page's title (``Tasks/Blunder Hills/Pack Mule Guide``
live, ``User:<account>/sandbox/Pack Mule`` for review). Under the account's sandbox every page is rewritten. Live, a page
that exists with the same text is left alone, the parent is edited (guarded on its revision), and any other page that
exists stops the run.
"""

import sys

sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

MODULE, BASE = sys.argv[1], sys.argv[2]
GO = "--go" in sys.argv
LISTS = {
    "Fewest Materials": "ordered by the number of raw materials each recipe takes in all",
    "Lowest Level First": "ordered by the Smithing level each recipe needs",
    "Up to Tab 2": "from the anvil's tabs 1 and 2",
    "Up to Tab 3": "from the anvil's tabs 1 to 3",
    "Up to Tab 4": "from the anvil's tabs 1 to 4",
}
#: The lists chosen by search, and the category each page is in.
CHOSEN = {name: f"Pack Mule {name}" for name in ("Up to Tab 2", "Up to Tab 3", "Up to Tab 4")}
NL = chr(10)

parent = f"""''Worked out from the game's anvil recipes; the game does not list these.''

The [[Tasks/Blunder Hills#Pack Mule Crafter|Pack Mule Crafter]] task counts the different items crafted. The table gives the count each of its levels needs, and the Smithing level the recipes up to that count need in each of the lists. The task's text adds that the Storage Chest, leaving town and dropping items are not allowed. In the game's code the count goes back to zero when the Storage Chest is opened and when an item is crafted with Quick Craft, and it shows 0 after any item that is not a card is picked up, until the next new item is crafted. An ingredient that is itself an anvil recipe is crafted first, and counts as an item.

{{{{#invoke:{MODULE}|levels}}}}

==Lists==
""" + "".join(f"* [[{BASE}/{name}|{name}]]: recipes {how}.{NL}" for name, how in LISTS.items())


def page(name: str, how: str) -> str:
    text = f"""Part of the [[{BASE}|Pack Mule Crafter Guide]]. The recipes {how}, in the order to craft; the list stops at the last level's count, and the Task Level marks the item that reaches a level. An ingredient that is itself an item of the list is the one crafted there. The materials needed add every craft of the list: a recipe is crafted as many times as the recipes after it take it, and at least once, to count it, so an item crafted once is not crafted again.
"""
    if name in CHOSEN:
        text += f"""
This list is chosen from the recipes of the tabs named, without the items on [[Data:Pack Mule Hard Items]] and without any recipe that takes one, to need the fewest different materials and, among those, the smallest quantity of any one.
"""
    text += f"""
{{{{#invoke:{MODULE}|crafts|list={name}}}}}

{{{{#invoke:{MODULE}|materials|list={name}}}}}
"""
    if name in CHOSEN:
        text += f"{NL}{{{{#ifeq:{{{{NAMESPACE}}}}||[[Category:{CHOSEN[name]}]]}}}}{NL}"
    return text


pages = {BASE: parent, **{f"{BASE}/{name}": page(name, how) for name, how in LISTS.items()}}
w = Wiki(DEFAULT_API)
w.log_in(*upload.credentials(None, None))
sandbox = BASE.startswith(f"User:{w.account.split('@')[0]}/sandbox/")


def revid(title: str) -> int:
    got = w._call({"action": "query", "format": "json", "prop": "revisions", "titles": title, "rvprop": "ids", "rvlimit": "1"})
    page_ = next(iter(got["query"]["pages"].values()))
    return int(page_["revisions"][0]["revid"]) if "revisions" in page_ else 0


for title, text in pages.items():
    base = revid(title)
    live = (w.read(title) or "").replace("\r\n", "\n") if base else ""
    if base and live.strip() == text.strip():
        print(title, "unchanged")
        continue
    if base and not sandbox and title != BASE:
        raise SystemExit(f"{title} exists with other text")
    print(title, "edit" if base else "new", len(live), "->", len(text))
    if GO:
        if revid(title) != base:
            raise SystemExit(f"{title} moved")
        w.edit(title, text, "Review draft" if sandbox else "Pack Mule Crafter Guide: the lists chosen from the first anvil tabs")
        assert (w.read(title) or "").replace("\r\n", "\n").strip() == text.strip()
        print("  saved")
