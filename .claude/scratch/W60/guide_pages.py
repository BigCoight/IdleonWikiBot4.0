"""The Pack Mule Crafter Guide pages: a parent with the levels, a page of the items to craft and a page of the materials.

    python .claude/scratch/W60/guide_pages.py <module> <base title> [--go]

``module`` is PackMule or PackMule/sandbox; ``base title`` the parent page's title (``Tasks/Blunder Hills/Pack Mule Guide``
live, ``User:<account>/sandbox/Pack Mule`` for review). Each of the two lists is drawn on both child pages. Refuses a page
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
CRAFTS, MATERIALS = "Items to Craft", "Materials Needed"

parent = f"""''Worked out from the game's anvil recipes; the game does not list these.''

The [[Tasks/Blunder Hills#Pack Mule Crafter|Pack Mule Crafter]] task counts the different items crafted. The table gives the count each of its levels needs, and the Smithing level the recipes up to that count need in each of the two lists. The task's text adds that the Storage Chest, leaving town and dropping items are not allowed. In the game's code the count goes back to zero when the Storage Chest is opened and when an item is crafted with Quick Craft, and it shows 0 after any item that is not a card is picked up, until the next new item is crafted. An ingredient that is itself an anvil recipe is crafted first, and counts as an item.

{{{{#invoke:{MODULE}|levels}}}}

==Pages==
* [[{BASE}/{CRAFTS}|{CRAFTS}]]: the recipes of each list, in the order to craft.
* [[{BASE}/{MATERIALS}|{MATERIALS}]]: the materials each list takes in all.

There are two lists: """ + ", and ".join(f"'''{name}''', {how}" for name, how in LISTS.items()) + ".\n"

crafts = f"""Part of the [[{BASE}|Pack Mule Crafter Guide]]. Each list is in the order to craft and stops at the last level's count; the Task Level marks the item that reaches a level. An ingredient that is itself an item of the list is the one crafted there.

""" + "\n\n".join(f"{{{{#invoke:{MODULE}|crafts|list={name}}}}}" for name in LISTS) + "\n"

materials = f"""Part of the [[{BASE}|Pack Mule Crafter Guide]]. The materials each list takes in all, summed over its crafts: a recipe is crafted as many times as the recipes after it take it, and at least once, to count it, so an item crafted once is not crafted again.

""" + "\n\n".join(f"{{{{#invoke:{MODULE}|materials|list={name}}}}}" for name in LISTS) + "\n"

pages = {BASE: parent, f"{BASE}/{CRAFTS}": crafts, f"{BASE}/{MATERIALS}": materials}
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
