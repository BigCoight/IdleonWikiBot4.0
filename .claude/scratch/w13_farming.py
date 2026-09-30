"""Farming's crops from one call, and the stickers with pictures and the depot's event stickers.

    python .claude/scratch/w13_farming.py SECTIONS [--sandbox] [--go]

Dry by default. Builds Module:Farming/data.json on 1.22 from SECTIONS and
guards it against the live page (new: `crops`, `eventStickers`, a sticker's
`image`; changed: a seed's `evolve`). Builds on the live pages:

- Module:Farming: `p.stickers` gains the Image column and the event stickers,
  and `p.crops` draws the crops, one tab per seed.
- Data:Farming Notes: the wiki's 330 crop names as `crops` notes, carried word
  for word from the live article's row calls, in the crops' id order.
- Farming: the List of Crops' 330 row calls become `{{#invoke:Farming|crops}}`.
  Refuses if the span holds anything but the calls and the table skeleton.

Renders the draft module against the draft data and the draft notes, and
prints the diffs and counts. `--sandbox` saves the live section beside the
draft on User:<account>/sandbox/Farming. `--go` publishes, revision-guarded,
and purges Farming.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from w13_common import ROOT, diff, publish, render, replace_once, revision  # noqa: E402, I001
from draft_module import Draft  # noqa: E402

from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.core.wiki.subjects.farming import farming_data  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402

MODULE, DATA, NOTES, ARTICLE = ("Module:Farming", "Module:Farming/data.json",
                                "Data:Farming Notes", "Farming")
GAMETABLE = "Module:GameTable"
BLOCK = HERE / "w13" / "farming_tables.lua"
CHANCE = HERE / "w13" / "gametable_chance.lua"
#: GameTable's chance function as it stands: a chance below 1e-15 comes out 0.
OLD_CHANCE = """--- A probability (0 to 1) as {{Chancedisplay}} draws it: "1 in N", the
--- percentage on hover. 0 or nil is a dash: the template writes 0 as "1 in INF".
--- Written out in full, since the template refuses exponent notation.
function p.chance(value)
    if value == nil or value <= 0 then return '&mdash;' end
    local text = string.format('%.15f', value):gsub('0+$', ''):gsub('%.$', '')
    return '{{Chancedisplay|' .. text .. '}}'
end
"""
SUMMARY = "Farming: crops drawn from game data in one call; sticker pictures and event stickers"
CALL = re.compile(r"\{\{FarmingCrops/row\|name=([^|}]*)\|seedtype=([^|}]*)\}\}")
START = "{{#vardefine:index|0}}\n<tabber>"
END = "</tabber>"
#: What may sit between the calls: the tabs, the tables and their heading rows.
SKELETON = re.compile(r"(\{\{#vardefine:index\|0\}\}|<tabber>|</tabber>|(\|-\|)?\w+=\{\{#vardefine:evoindex\|0\}\}"
                      r"|\{\| class='wikitable'|!Name!!Evo-Chance!!Time to collect!!Base Exp|\|\}|\s)")


def guarded_data(live: dict, new: dict) -> None:
    extra = set(new) - set(live)
    assert extra == {"crops", "eventStickers"}, extra
    for key in set(live) - {"_generated", "seeds", "stickers"}:
        assert live[key] == new[key], f"{key} differs"
    for before, after in zip(live["stickers"], new["stickers"], strict=True):
        assert {k: v for k, v in after.items() if k != "image"} == before, before["name"]
    for before, after in zip(live["seeds"], new["seeds"], strict=True):
        moved = {k for k in before if before[k] != after[k]}
        assert moved <= {"evolve"}, (before["name"], moved)
        if moved:
            print(f"  seed {before['name']}: evolve {before['evolve']} -> {after['evolve']}")
    print(f"{DATA}: {len(new['crops'])} crops, {len(new['eventStickers'])} event stickers; "
          f"stickers gain image; nothing else moves")


def crop_span(article: str) -> tuple[int, int, list[tuple[str, str]]]:
    start = article.find(START)
    assert start >= 0 and article.find(START, start + 1) < 0, "the crops' tabber is not there once"
    end = article.find(END, start) + len(END)
    span = article[start:end]
    calls = CALL.findall(span)
    rest = SKELETON.sub("", CALL.sub("", span))
    if rest:
        raise SystemExit(f"refused: the crops' span holds more than calls: {rest[:200]!r}")
    return start, end, calls


def notes_text(live: str, names: list[str]) -> str:
    lines = "".join(f"{{{{TableNote|crops|{crop}|crop={name}}}}}\n" for crop, name in enumerate(names))
    text = replace_once(live, "\n|}", "\n" + lines.rstrip("\n") + "\n|}")
    text = replace_once(
        text,
        "* <code>stickers</code>: row = the sticker's name; columns <code>name</code>, <code>seed</code>, "
        "<code>bonus</code>",
        "* <code>stickers</code>: row = the sticker's name; columns <code>image</code>, <code>name</code>, "
        "<code>seed</code>, <code>bonus</code>\n"
        "* <code>crops</code>: row = the crop's id (its picture is FarmCrop<id>); argument "
        "<code>crop</code> is the wiki's name for it. The game names no crop: without a note a crop "
        "shows as its seed and place (Basic 1).",
    )
    return text


def module_text(live: str) -> str:
    at = live.find("function p.stickers(frame)")
    assert at >= 0 and live.rstrip().endswith("return p")
    head = replace_once(live[:at], "-- p.stickers   every sticker: name, seed, bonus",
                        "-- p.stickers   every sticker: picture, name, seed, bonus; then the\n"
                        "--              event-shop stickers the depot shows and counts in no total\n"
                        "-- p.crops      every crop, a tab per seed: picture and name, chance to\n"
                        "--              evolve, growing time, EXP")
    return head + BLOCK.read_text(encoding="utf-8")


def main() -> None:
    sections = Path(sys.argv[1])
    w = Wiki(DEFAULT_API)
    page = farming_data(Source.for_version(Version("1.22", sections)), "1.22")
    guarded_data(json.loads(w.read(DATA) or "{}"), json.loads(page.text))
    bases = {title: revision(w, title) for title in (DATA, MODULE, NOTES, ARTICLE, GAMETABLE)}
    for title, base in bases.items():
        print(f"{title}: revid {base['revid']}, last editor {base['user']}")
    live = {title: w.read(title) or "" for title in (MODULE, NOTES, ARTICLE, GAMETABLE)}
    start, end, calls = crop_span(live[ARTICLE])
    print(f"{ARTICLE}: {len(calls)} crop calls")
    new = {
        MODULE: module_text(live[MODULE]),
        NOTES: notes_text(live[NOTES], [name for name, _seed in calls]),
        ARTICLE: live[ARTICLE][:start] + "{{#invoke:Farming|crops}}" + live[ARTICLE][end:],
        GAMETABLE: replace_once(live[GAMETABLE], OLD_CHANCE, CHANCE.read_text(encoding="utf-8")),
    }
    for title in new:
        if title != NOTES:
            diff(title, live[title], new[title])
    print(f"{NOTES}: +{len(calls)} crop notes, the tables list gains crops and the sticker image")
    w.log_in(*upload.credentials(None, None))
    # The draft reads the draft notes: the console's mw.title.new answers the
    # notes page with them. Nothing is saved.
    level = 1
    while f"]{'=' * level}]" in new[NOTES]:
        level += 1
    lua = (f"local draftNotes = [{'=' * level}[{new[NOTES]}]{'=' * level}]\n"
           "local realNew = mw.title.new\n"
           "mw.title.new = function(t, ...) if t == 'Data:Farming Notes' then "
           "return { getContent = function() return draftNotes end } end "
           "return realNew(t, ...) end" + chr(10)
           # The draft GameTable chance, patched into the live one for this run.
           + "do local p = require('Module:GameTable')" + chr(10)
           + CHANCE.read_text(encoding="utf-8") + "end" + chr(10) + new[MODULE])
    # A tabber from extensionTag is a strip marker: the check reads its text.
    lua = replace_once(lua, r"return frame:extensionTag('tabber', table.concat(tabs, '\n|-|\n'))",
                       r"return '<tabber>' .. table.concat(tabs, '\n|-|\n') .. '</tabber>'")
    draft = Draft(w, MODULE, lua, page.text)
    drawn = {call: draft.expand(call) for call in ("{{#invoke:Farming|crops}}", "{{#invoke:Farming|stickers}}")}
    for call, text in drawn.items():
        (HERE / "w13" / f"farming_{call.split('|')[1][:-2]}.wiki").write_text(text, encoding="utf-8")
        print(call, render(w, text, ARTICLE))
    if "--sandbox" in sys.argv:
        user = w._call({"action": "query", "format": "json", "meta": "userinfo"})["query"]["userinfo"]["name"]
        title = f"User:{user}/sandbox/Farming"
        text = ("Live List of Crops and Sticker Depot (first), the drafts (second).\n\n== Live: crops ==\n"
                + live[ARTICLE][start:end] + "\n\n== Draft: crops ==\n" + drawn["{{#invoke:Farming|crops}}"]
                + "\n\n== Live: stickers ==\n{{#invoke:Farming|stickers}}\n\n== Draft: stickers ==\n"
                + drawn["{{#invoke:Farming|stickers}}"])
        w.edit(title, text, "W13 sandbox: Farming's crops and stickers beside their drafts")
        print("sandbox saved:", title)
    if "--go" not in sys.argv:
        print("nothing published")
        return
    publish(w, {GAMETABLE: new[GAMETABLE], DATA: page.text, NOTES: new[NOTES], MODULE: new[MODULE],
                ARTICLE: new[ARTICLE]}, bases,
            SUMMARY)
    w._call({"action": "purge", "format": "json", "titles": ARTICLE}, post=True)
    print("purged", ARTICLE)


if __name__ == "__main__":
    main()
