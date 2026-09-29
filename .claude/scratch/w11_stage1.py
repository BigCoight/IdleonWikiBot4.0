"""W11 stage 1: the data pages, the notes page, and the sandboxes. No article.

Creates, each only if the title is free when it is written:

- Module:Area/data.json and Data:Area Notes, which nothing reads yet;
- the /sandbox copies of Module:Area, Module:AreaMapDisplay, Module:StarSigns,
  Template:AreaSection and Template:Worldtable/row (the wiki's own convention,
  as Module:NumberFormater/sandbox), each reading the other sandboxes;
- User:BigCoight/sandbox/W11 Worlds, the migrated Worlds page on the sandboxes;
  W11 Area links, 20 {{Area}} links live and drafted side by side; and W11 Star
  Signs, both forms of Part B side by side.

And rewrites Module:StarSigns/data.json, refusing if anything but the new fields
(each sign's row, x and y; the charts) differs from the live page.

    python .claude/scratch/w11_stage1.py          dry run; texts to .claude/scratch/w11_stage1/
    python .claude/scratch/w11_stage1.py --go     write
"""

from __future__ import annotations

import json
import pathlib
import re
import sys

sys.path.insert(0, ".")
sys.path.insert(0, ".claude/scratch")
import area_migrate  # noqa: E402

from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.core.wiki.subjects import area, star_signs  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402

OUT = pathlib.Path(".claude/scratch/w11_stage1")
WIKI = pathlib.Path("wiki")
SANDBOX = "User:BigCoight/sandbox/W11"
SUMMARY = "W11 stage 1: area data, notes and sandboxes, drawn from the game's data (not yet used by any article)"
#: The 20 names the Area links sandbox draws: game names, the wiki's spellings,
#: the wiki's markers, a colosseum, World 7's second half, and one no map has.
SAMPLE = [
    "Froggy Fields", "Spore Meadows", "Blunder Hills", "Efaunts Tomb", "Efaunt's Tomb",
    "The Ol Straightaway", "Castle Interior", "Emperor's Castle", "Amarok Arena",
    "Spike Surprise", "Heaty Hole", "Meel's Crypt", "Dewdrop Colosseum",
    "Chillsnap Colosseum", "Valley of the Beans", "The Rift", "Shimmerfin Grove",
    "Deep End of the Koipond", "Dreadnaught Chamber", "Companion Park",
]

w = Wiki(DEFAULT_API)


def sandboxed(text: str) -> str:
    """A draft reading the other drafts."""
    return (text.replace("require('Module:Area')", "require('Module:Area/sandbox')")
                .replace("{{#invoke:AreaMapDisplay|", "{{#invoke:AreaMapDisplay/sandbox|")
                .replace("{{#invoke:Area|", "{{#invoke:Area/sandbox|"))


def uncategorised(text: str) -> str:
    """A sandbox copy stays out of the template's categories."""
    return re.sub(r"\[\[[Cc]ategory:[^\]]*\]\]\n?", "", text)


def worlds_page() -> str:
    notes = area_migrate.notes_of((WIKI / "Data_Area_Notes.wiki").read_text(encoding="utf-8"))
    new = area_migrate.migrate(w.read("Worlds") or "", notes)
    new = (new.replace("{{AreaSection|", "{{AreaSection/sandbox|")
              .replace("{{Worldtable/row|", "{{Worldtable/row/sandbox|")
              .replace("{{#invoke:AreaMapDisplay|", "{{#invoke:AreaMapDisplay/sandbox|"))
    return ("''W11 sandbox: the Worlds page as the migration writes it, drawn by the drafts "
            "([[Module:AreaMapDisplay/sandbox]], [[Template:AreaSection/sandbox]], "
            "[[Template:Worldtable/row/sandbox]]). Nothing here stores a Cargo row.''\n\n" + new)


def links_page() -> str:
    rows = "".join(f"|-\n| {name} || {{{{Area|{name}}}}} || {{{{#invoke:Area/sandbox|run|Area={name}}}}}\n"
                   for name in SAMPLE)
    return ("''W11 sandbox: {{tl|Area}} as it is (AreaData) and as drafted (Module:Area/data.json "
            "and Data:Area Notes). Hover a link for its map.''\n\n"
            "{| class=\"wikitable\"\n! Name !! Live !! Draft\n" + rows + "|}\n")


def star_signs_page() -> str:
    return """''W11 sandbox: Part B's two forms side by side, for the maintainer to choose. Form 1 is a generated picture, labels drawn in; Form 2 is the game's picture with the icons and labels placed by a module from the data page.''

== Chronus star chart ==
=== Now ===
[[File:Cronuschart.png]]
=== Form 1: generated ===
[[File:Chronus Star Chart.png]]
=== Form 2: picture and module ===
{{#invoke:StarSigns/sandbox|chart|chart=Chronus}}

== World 1's constellations ==
=== Form 1: generated ===
[[File:Blunder Hills Constellations Map.png]]
=== Form 2: picture and module ===
{{#invoke:AreaMapDisplay/sandbox|map|World=1|constellations=1}}
"""


def pages() -> list[tuple[str, str, str]]:
    source = Source.for_version(Version("1.22", pathlib.Path("generated/sections")))
    notes = (WIKI / "Data_Area_Notes.wiki").read_text(encoding="utf-8")
    area_section = (WIKI / "Template_AreaSection.wiki").read_text(encoding="utf-8")
    return [
        ("Module:Area/data.json", area.area_data(source, "1.22").text, "json"),
        ("Data:Area Notes", sandboxed(notes), ""),
        ("Module:Area/sandbox", (WIKI / "Module_Area.lua").read_text(encoding="utf-8"), ""),
        ("Module:AreaMapDisplay/sandbox", sandboxed((WIKI / "Module_AreaMapDisplay.lua").read_text(encoding="utf-8")), ""),
        ("Template:AreaSection/sandbox", uncategorised(sandboxed(area_section)), ""),
        ("Template:Worldtable/row/sandbox",
         uncategorised((WIKI / "Template_Worldtable_row.wiki").read_text(encoding="utf-8")), ""),
        ("Module:StarSigns/sandbox", (WIKI / "Module_StarSigns.lua").read_text(encoding="utf-8"), ""),
        (f"{SANDBOX} Worlds", worlds_page(), ""),
        (f"{SANDBOX} Area links", links_page(), ""),
        (f"{SANDBOX} Star Signs", star_signs_page(), ""),
    ], star_signs.star_signs_data(source, "1.22").text


def revision(title: str) -> dict | None:
    got = w._call({"action": "query", "format": "json", "prop": "revisions", "titles": title,
                   "rvprop": "ids|user", "rvlimit": "1"})
    page = next(iter(got["query"]["pages"].values()))
    return None if "missing" in page else page["revisions"][0]


def only_new_fields(live: dict, new: dict) -> list[str]:
    """What differs between the live and new Star Signs data, beyond the new fields."""
    problems = []
    if set(new) - set(live) != {"charts"} or set(live) - set(new):
        problems.append(f"top-level keys {sorted(set(live))} -> {sorted(set(new))}")
    if len(live["signs"]) != len(new["signs"]):
        problems.append("sign count")
    for old, one in zip(live["signs"], new["signs"], strict=False):
        trimmed = {k: v for k, v in one.items() if k not in ("row", "x", "y")}
        if trimmed != old:
            problems.append(f"sign {old.get('name')}: {old} -> {trimmed}")
    return problems


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    listed, signs_text = pages()
    for title, text, model in listed:
        name = re.sub(r"[^\w.-]+", "_", title)
        (OUT / name).write_text(text, encoding="utf-8")
        state = "exists: REFUSED" if revision(title) else "new"
        print(f"{state:16} {title}  ({len(text.encode()):,} bytes{', ' + model if model else ''})")
    live_signs = w.read("Module:StarSigns/data.json") or "{}"
    base = revision("Module:StarSigns/data.json")
    problems = only_new_fields(json.loads(live_signs), json.loads(signs_text))
    (OUT / "Module_StarSigns_data.json").write_text(signs_text, encoding="utf-8")
    print(f"{'rewrite':16} Module:StarSigns/data.json  (revision {base['revid']} by {base['user']}; "
          f"{'only the new fields differ' if not problems else problems[:3]})")
    if "--go" not in sys.argv:
        return
    if problems or any(revision(title) for title, _, _ in listed):
        raise SystemExit("refused: a title is taken or the data differs beyond the new fields")
    w.log_in(*upload.credentials(None, None))
    if revision("Module:StarSigns/data.json")["revid"] != base["revid"]:
        raise SystemExit("Module:StarSigns/data.json moved since it was read")
    w.edit("Module:StarSigns/data.json", signs_text,
           "Star signs: each sign's row and place on its chart, and the charts (W11)", content_model="json")
    print("saved Module:StarSigns/data.json")
    for title, text, model in listed:
        if revision(title):
            raise SystemExit(f"{title} was created meanwhile; stopped")
        w.edit(title, text, SUMMARY, content_model=model)
        print(f"saved {title}")


if __name__ == "__main__":
    main()
