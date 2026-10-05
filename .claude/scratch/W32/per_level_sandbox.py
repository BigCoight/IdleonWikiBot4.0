"""Sets 2 and 3 as sandbox drafts whose source is the module call.

Each changed module is saved as ``Module:<Name>/sandbox/Per Level`` (its data as
``.../data.json`` beside it), requiring the drafts of GameTable and PerLevel;
each page the sets change gets ``User:BigCoight/sandbox/Per Level/<Page>``:
the page's own calls of the changed functions, the module named as its draft,
or, for a page whose text changes, the page's new text the same way (its
categories left out). A Changes page lists every page, what changes on it, and
the diff of every page whose text changes.

Dry run without ``--go``: prints every title it would write and builds the texts
in ``per_level/`` beside this script. With ``--go`` it writes them, refusing any
title that exists and was last edited by someone other than the bot.
"""
import difflib
import json
import pathlib
import re
import sys

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

here = pathlib.Path(__file__).parent
wt = here.parents[2]
out = here / "per_level"
out.mkdir(exist_ok=True)
DRAFT = "sandbox/Per Level"
SANDBOX = "User:BigCoight/sandbox/Per Level"
SUMMARY = "Per-level drafts for review"
BOT = "BigCoight"

#: The modules the sets change, and whether each has a data page of its own here.
MODULES = {
    "GameTable": False, "PerLevel": False, "CardTable": False, "Stamps": True, "Caverns": True,
    "Farming": True, "PostOffice": True, "Research": True, "Spelunking": True, "Sneaking": True,
    "BigFish": True, "Bosses": True, "Dungeons": True, "Divinity": True, "Bonuses": True,
}

#: Pages whose own calls change: page -> the functions of each module it calls
#: that the sets change (a template that wraps a call is expanded to it).
CALLED = {
    "Cards": ("CardTable", ["render"]),
    "The Caverns/Minau": ("Caverns", ["measurements"]),
    "The Caverns/Underground Overgrowth": ("Caverns", ["jars", "collectibles", "monumentRewards"]),
    "The Caverns/Shallow Caverns": ("Caverns", ["monumentRewards"]),
    "The Caverns/Glowshroom Tunnels": ("Caverns", ["monumentRewards"]),
    "Farming": ("Farming", ["landRanks", "stickers"]),
    "Post Office": ("PostOffice", ["boxes"]),
    "Research": ("Research", ["grid"]),
    "Spelunking": ("Spelunking", ["shop"]),
    "Sneaking": ("Sneaking", ["gems"]),
    "Secrets": ("BigFish", ["advice"]),
    "Emperor": ("Bosses", ["showdowns"]),
}
#: Wrapper templates, as the call each one makes.
WRAPPERS = {
    "CardTable": "{{#invoke:CardTable|render|category={{{category|}}}|caption={{{caption|}}}|where={{{where|}}}}}",
    "SpelunkingShopTable": "{{#invoke:Spelunking|shop|caption={{{caption|Spelunking Shop Upgrades}}}"
                           "|limit={{{limit|200}}}}}",
    "EmperorShowdowns": "{{#invoke:Bosses|showdowns}}",
}
#: Pages whose text changes: their new text is built by set_pages.py.
REWRITTEN = ["Stamps", "Dungeons", "Divinity", "Woodular Shrine", "Isaccian Shrine", "Crystal Shrine",
             "Pantheon Shrine", "Clover Shrine", "Summereading Shrine", "Crescent Shrine", "Undead Shrine"]
#: Bonus lists the data changes reach: the gods' names, the shrines.
LISTS = ["Class EXP", "Total Damage", "Drop Rate", "Skill EXP"]


def calls(text: str, start: str) -> list[str]:
    """Every template call in ``text`` that begins with ``start``, braces balanced."""
    found = []
    at = text.find(start)
    while at >= 0:
        depth, end = 0, at
        while end < len(text):
            if text.startswith("{{", end):
                depth, end = depth + 1, end + 2
            elif text.startswith("}}", end):
                depth, end = depth - 1, end + 2
                if depth == 0:
                    break
            else:
                end += 1
        found.append(text[at:end])
        at = text.find(start, end)
    return found


def drafted(text: str) -> str:
    """A module or page's text with every changed module named as its draft."""
    for name, has_data in MODULES.items():
        text = re.sub(r"require\('Module:" + name + r"'\)", f"require('Module:{name}/{DRAFT}')", text)
        text = re.sub(r"(\{\{#invoke:\s*)" + name + r"(\s*\|)", r"\g<1>" + f"{name}/{DRAFT}" + r"\g<2>", text)
        if has_data:
            text = text.replace(f"'Module:{name}/data.json'", f"'Module:{name}/{DRAFT}/data.json'")
    return text


def without_categories(text: str) -> str:
    return re.sub(r"\[\[Category:[^\]]*\]\]\n?", "", text)


w = Wiki(DEFAULT_API)
writes: dict[str, tuple[str, str]] = {}
for name, has_data in MODULES.items():
    source = (wt / "wiki" / f"Module_{name}.lua").read_text(encoding="utf-8")
    writes[f"Module:{name}/{DRAFT}"] = (drafted(source), "Scribunto")
    if has_data:
        data = (wt / "generated/exported/1.22/wiki" / f"{name}-data.json").read_text(encoding="utf-8")
        writes[f"Module:{name}/{DRAFT}/data.json"] = (data, "json")

changes = ["Every page the per-level sets change. A page whose calls change shows the calls as the page "
           "makes them, drawn by the drafts; a page whose text changes shows its new text, and its diff "
           "is below.", ""]
for page, (module, functions) in CALLED.items():
    text = w.read(page) or ""
    found = []
    for wrapper, call in WRAPPERS.items():
        if call.startswith("{{#invoke:" + module + "|"):
            for one in calls(text, "{{" + wrapper):
                args = dict(re.findall(r"\|\s*([a-z]+)\s*=\s*([^|}]*)", one))
                found.append(re.sub(r"\{\{\{([a-z]+)\|([^}]*)\}\}\}", lambda m: args.get(m.group(1), m.group(2)), call))
    for one in calls(text, "{{#invoke:" + module + "|"):
        function = one[len("{{#invoke:" + module + "|"):].split("|")[0].split("}")[0].strip()
        if function in functions:
            found.append(one)
    assert found, page
    body = f"Calls from [[{page}]], drawn by the drafts.\n\n" + "\n\n".join(drafted(one) for one in found) + "\n"
    writes[f"{SANDBOX}/{page}"] = (body, "wikitext")
    changes.append(f"* [[{SANDBOX}/{page}|{page}]]: {len(found)} call(s) of Module:{module} "
                   f"({', '.join(functions)}), each bonus filled per level with a box.")

pages = here / "pages"
diffs = []
for page in REWRITTEN:
    old = (pages / f"{page}.old.wiki").read_text(encoding="utf-8")
    new = (pages / f"{page}.new.wiki").read_text(encoding="utf-8")
    writes[f"{SANDBOX}/{page}"] = (drafted(without_categories(new)), "wikitext")
    changes.append(f"* [[{SANDBOX}/{page}|{page}]]: the page's text changes (diff below).")
    rows = []
    for line in difflib.unified_diff(old.splitlines(), new.splitlines(), lineterm="", n=0):
        if line.startswith(("+++", "---", "@@")):
            continue
        colour = "rgba(220,40,40,0.22)" if line[:1] == "-" else "rgba(40,170,60,0.22)"
        rows.append(f'<div style="background-color:{colour};white-space:pre-wrap;font-family:monospace">'
                    f"<nowiki>{line}</nowiki></div>")
    diffs.append(f"=== {page} ===\n" + "\n".join(rows))

lists = "\n\n".join("{{#invoke:Bonuses/" + DRAFT + "|list|title=" + stat + "|stat=" + stat + "}}" for stat in LISTS)
writes[f"{SANDBOX}/Bonus Lists"] = ("Bonus lists the data's changes reach, drawn by the draft.\n\n" + lists + "\n",
                                    "wikitext")
changes.append(f"* [[{SANDBOX}/Bonus Lists|Bonus lists]]: {', '.join(LISTS)}: each god's link bonus named by "
               "the god that grants it, and the shrines' text without the save's readout.")
changes += ["", "== Text changes ==", *diffs]
writes[f"{SANDBOX}/Changes"] = ("\n".join(changes) + "\n", "wikitext")

for title, (text, model) in writes.items():
    safe = title.replace(":", "_").replace("/", "__")
    (out / f"{safe}.txt").write_text(text, encoding="utf-8")
    print(f"{model:9} {len(text):8} {title}")
print(len(writes), "pages")

if "--go" not in sys.argv:
    sys.exit("dry run: nothing written")
w.log_in(*upload.credentials(None, None))
revisions = w.revisions(list(writes))
for title in writes:
    rev = revisions.get(title)
    if rev and rev.user != BOT:
        sys.exit(f"{title} was last edited by {rev.user}; stopping before any write")
for title, (text, model) in writes.items():
    w.edit(title, text, SUMMARY)
    print("saved", title, w.revisions([title])[title].revid)
