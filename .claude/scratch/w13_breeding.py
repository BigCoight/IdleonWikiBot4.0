"""Breeding's Unlockable Mobs and Upgrade Tab drawn from game data.

    python .claude/scratch/w13_breeding.py SECTIONS [--sandbox] [--go]

Dry by default. Builds Module:Breeding/data.json on 1.22 from SECTIONS and
guards it against the live page (new: `mobs`, `upgrades`). Builds on the
live pages:

- Module:Breeding: `p.mobs` (a tab per world) and `p.upgrades` added.
- Data:Breeding Notes: each world's first mob's "Unlocked From", carried word
  for word from the live tables, as `mobs` notes.
- Breeding: the Unlockable Mobs tabber becomes `{{#invoke:Breeding|mobs}}` and
  the Upgrade Tab table `{{#invoke:Breeding|upgrades}}`.

Renders the drafts against the draft notes. `--modules` saves the data and module pages first (nothing calls the new
functions yet), so the sandbox draws live calls. `--sandbox` saves the live tables
beside the drafts on User:<account>/sandbox/Breeding. `--go` publishes,
revision-guarded, and purges Breeding.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from w13_common import diff, publish, render, replace_once, revision  # noqa: E402, I001
from draft_module import Draft  # noqa: E402

from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.core.wiki.subjects.breeding import breeding_data  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402

MODULE, DATA, NOTES, ARTICLE = ("Module:Breeding", "Module:Breeding/data.json", "Data:Breeding Notes",
                                "Breeding")
BLOCK = HERE / "w13" / "breeding_tables.lua"
SUMMARY = "Breeding: Unlockable Mobs and the Upgrade Tab drawn from game data"
MOBS = ("<tabber>\nWorld 1=", "</tabber>")
UPGRADES = ("{| class='wikitable'\n!Level<br/>Unlocked!!Upgrade", "\n|}")


def span(text: str, start: str, end: str) -> tuple[int, int]:
    at = text.find(start)
    assert at >= 0 and text.find(start, at + 1) < 0, f"{start[:40]!r} is not there once"
    return at, text.find(end, at) + len(end)


def live_rows(tabber: str) -> list[list[str]]:
    """Every mob row of the live tabber, its cells in order, world after world."""
    rows = []
    for table in tabber.split("{|")[1:]:
        for row in table.split("\n|-\n")[1:]:
            line = row.split("\n")[0]
            if line.startswith("|") and not line.startswith("|}"):
                rows.append([cell.strip() for cell in line[1:].split("||")])
    return rows


def mob_notes(mobs: list[dict[str, object]], rows: list[list[str]]) -> str:
    """The live cells the module would draw differently, as `mobs` notes, word for word.

    A world's first mob's Unlocked From, and the name and pictures of a mob the
    wiki names its own way. A cell attribute (Dog's shiny tint) is carried as a
    span of the same class.
    """
    assert len(mobs) == len(rows), f"{len(mobs)} mobs, {len(rows)} live rows"
    lines = []
    for at, (mob, cells) in enumerate(zip(mobs, rows, strict=True)):
        name = str(mob["name"])
        args = []
        for field, cell, want in (("name", cells[0], name),
                                  ("normal", cells[1], f"[[File:{name} Walking.gif|48px]]"),
                                  ("shiny", cells[2], f"[[File:{name} Shiny.gif|48px]]")):
            if cell != want:
                found = re.fullmatch(r"class='(\w+)'\|(.*)", cell)
                args.append(f"{field}=" + (f'<span class="{found[1]}">{found[2]}</span>' if found else cell))
        if at == 0 or mobs[at - 1]["world"] != mob["world"]:
            args.append(f"from={cells[-1]}")
        if args:
            lines.append("{{TableNote|mobs|" + name + "|" + "|".join(args) + "}}")
    return "\n".join(lines)


def main() -> None:
    sections = Path(sys.argv[1])
    w = Wiki(DEFAULT_API)
    page = breeding_data(Source.for_version(Version("1.22", sections)), "1.22")
    live_data, new_data = json.loads(w.read(DATA) or "{}"), json.loads(page.text)
    assert set(new_data) - set(live_data) <= {"mobs", "upgrades"} and set(live_data) <= set(new_data),         set(new_data) ^ set(live_data)
    for key in set(live_data) - {"_generated", "mobs", "upgrades"}:
        assert live_data[key] == new_data[key], f"{key} differs"
    print(f"{DATA}: {len(new_data['mobs'])} mobs, {len(new_data['upgrades'])} upgrades; nothing else moves")
    bases = {title: revision(w, title) for title in (DATA, MODULE, NOTES, ARTICLE)}
    for title, base in bases.items():
        print(f"{title}: revid {base['revid']}, last editor {base['user']}")
    live = {title: w.read(title) or "" for title in (MODULE, NOTES, ARTICLE)}
    article = live[ARTICLE]
    spans = {"mobs": span(article, *MOBS), "upgrades": span(article, *UPGRADES)}
    lines = mob_notes(new_data["mobs"], live_rows(article[slice(*spans["mobs"])]))
    print("mob notes:\n" + lines)
    notes = replace_once(live[NOTES], "\n|}", "\n" + lines + "\n|}")
    head = replace_once(live[MODULE], "-- p.arena        every Arena reward, in the game's order",
                        "-- p.arena        every Arena reward, in the game's order\n"
                        "-- p.mobs         every breedable mob, a tab per world\n"
                        "-- p.upgrades     every upgrade: level it opens at, costs, bonus per level")
    at = head.rfind("return p")
    new_article = article
    for name, (start, end) in sorted(spans.items(), key=lambda pair: -pair[1][0]):
        new_article = new_article[:start] + "{{#invoke:Breeding|" + name + "}}" + new_article[end:]
    new = {MODULE: head[:at] + BLOCK.read_text(encoding="utf-8"), NOTES: notes, ARTICLE: new_article}
    # Once the module holds its new functions (a --modules run), it is kept as it is.
    if "function p.mobs(" in live[MODULE]:
        new[MODULE] = live[MODULE]
    if "TableNote|mobs|" in live[NOTES]:
        new[NOTES] = live[NOTES]
    diff(MODULE, live[MODULE], new[MODULE])
    diff(NOTES, live[NOTES], new[NOTES])
    print(f"{ARTICLE}: two tables become calls ({len(article) - len(new_article):,} bytes fewer)")
    w.log_in(*upload.credentials(None, None))
    level = 1
    while f"]{'=' * level}]" in notes:
        level += 1
    lua = (f"local draftNotes = [{'=' * level}[{notes}]{'=' * level}]\n"
           "local realNew = mw.title.new\n"
           "mw.title.new = function(t, ...) if t == 'Data:Breeding Notes' then "
           "return { getContent = function() return draftNotes end } end return realNew(t, ...) end\n"
           + new[MODULE])
    lua = replace_once(lua, r"return frame:extensionTag('tabber', table.concat(tabs, '\n|-|\n'))",
                       r"return '<tabber>' .. table.concat(tabs, '\n|-|\n') .. '</tabber>'")
    draft = Draft(w, MODULE, lua, page.text)
    drawn = {}
    for name in spans:
        drawn[name] = draft.expand("{{#invoke:Breeding|" + name + "}}")
        (HERE / "w13" / f"breeding_{name}.wiki").write_text(drawn[name], encoding="utf-8")
        print("{{#invoke:Breeding|" + name + "}}", render(w, drawn[name], ARTICLE))
    missing = sorted({one for one in re.findall(r"\[\[File:([^|\]]+)", "".join(drawn.values()))})
    got = {}
    for start in range(0, len(missing), 50):
        query = w._call({"action": "query", "format": "json",
                         "titles": "|".join("File:" + one for one in missing[start:start + 50])})
        got.update({page_["title"]: "missing" in page_ for page_ in query["query"]["pages"].values()})
    print("files linked", len(missing), "missing", [title for title, gone in got.items() if gone])
    if "--modules" in sys.argv:
        # The module gains p.mobs and p.upgrades, and the notes the mobs notes,
        # which nothing reads yet.
        publish(w, {DATA: page.text, NOTES: new[NOTES], MODULE: new[MODULE]}, bases, SUMMARY + " (module and data only; the article is unchanged)")
        drawn = {name: "{{#invoke:Breeding|" + name + "}}" for name in spans}
    if "--sandbox" in sys.argv:
        user = w._call({"action": "query", "format": "json", "meta": "userinfo"})["query"]["userinfo"]["name"]
        title = f"User:{user}/sandbox/Breeding"
        text = "Each live table (first) and its draft (second).\n"
        for name, (start, end) in spans.items():
            text += f"\n== Live: {name} ==\n" + article[start:end] + f"\n\n== Draft: {name} ==\n" + drawn[name] + "\n"
        w.edit(title, text, "W13 sandbox: Breeding's mobs and upgrades beside their drafts")
        print("sandbox saved:", title)
    if "--go" not in sys.argv:
        print("nothing published")
        return
    publish(w, {DATA: page.text, NOTES: new[NOTES], MODULE: new[MODULE], ARTICLE: new[ARTICLE]}, bases,
            SUMMARY)
    w._call({"action": "purge", "format": "json", "titles": ARTICLE}, post=True)
    print("purged", ARTICLE)


if __name__ == "__main__":
    main()
