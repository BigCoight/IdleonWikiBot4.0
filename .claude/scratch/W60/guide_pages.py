"""The Pack Mule Crafter Guide pages: a parent with the levels, and a page for each list holding its items to craft and its materials.

    python .claude/scratch/W60/guide_pages.py <module> <base title> [--go]

``module`` is PackMule or PackMule/sandbox; ``base title`` the parent page's title (``Tasks/Blunder Hills/Pack Mule Guide``
live, ``User:<account>/sandbox/Pack Mule`` for review). Refuses a page
that exists, unless it is under the account's sandbox.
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
}
parent = f"""''Worked out from the game's anvil recipes; the game does not list these.''

The [[Tasks/Blunder Hills#Pack Mule Crafter|Pack Mule Crafter]] task counts the different items crafted. The table gives the count each of its levels needs, and the Smithing level the recipes up to that count need in each of the two lists. The task's text adds that the Storage Chest, leaving town and dropping items are not allowed. In the game's code the count goes back to zero when the Storage Chest is opened and when an item is crafted with Quick Craft, and it shows 0 after any item that is not a card is picked up, until the next new item is crafted. An ingredient that is itself an anvil recipe is crafted first, and counts as an item.

{{{{#invoke:{MODULE}|levels}}}}

==Lists==
""" + "".join(f"* [[{BASE}/{name}|{name}]]: recipes {how}.{chr(10)}" for name, how in LISTS.items())


def page(name: str, how: str) -> str:
    return f"""Part of the [[{BASE}|Pack Mule Crafter Guide]]. The recipes {how}, in the order to craft; the list stops at the last level's count, and the Task Level marks the item that reaches a level. An ingredient that is itself an item of the list is the one crafted there. The materials needed add every craft of the list: a recipe is crafted as many times as the recipes after it take it, and at least once, to count it, so an item crafted once is not crafted again.

{{{{#invoke:{MODULE}|crafts|list={name}}}}}

{{{{#invoke:{MODULE}|materials|list={name}}}}}
"""


pages = {BASE: parent, **{f"{BASE}/{name}": page(name, how) for name, how in LISTS.items()}}
w = Wiki(DEFAULT_API)
w.log_in(*upload.credentials(None, None))
sandbox = BASE.startswith(f"User:{w.account.split('@')[0]}/sandbox/")
for title, text in pages.items():
    g = w._call({"action": "query", "format": "json", "titles": title})
    exists = "missing" not in next(iter(g["query"]["pages"].values()))
    print(title, "EXISTS" if exists else "new", len(text))
    if exists and not sandbox:
        raise SystemExit(f"{title} exists")
    if GO:
        w.edit(title, text, "Review draft" if sandbox else "Pack Mule Crafter Guide")
        assert (w.read(title) or "").replace("\r\n", "\n").strip() == text.strip()
        print("  saved")
