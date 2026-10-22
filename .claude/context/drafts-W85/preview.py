"""Render each module draft against its draft rows with action=parse; saves nothing.

A preview variant reads the draft rows inline (the data pages are not sent yet):
`T.rows` answers the changed tables from the built data page, and the item
sources' Cargo query gets the Arcade row the new data would store.
"""
import json
import re
import sys

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

ROOT = "../../../generated/exported/1.23/wiki/"
w = Wiki(DEFAULT_API)


def rows_shim(subject: str, file: str, tables: list[str]) -> str:
    data = json.load(open(ROOT + file, encoding="utf-8"))["_tables"]
    draft = {name: data[name]["rows"] for name in tables}
    return (
        "\nlocal _draftRows = T.rows\n"
        f"local DRAFT = mw.text.jsonDecode([==[{json.dumps(draft, ensure_ascii=False)}]==])\n"
        f"T.rows = function(s, n, a) if s == '{subject}' and DRAFT[n] then return DRAFT[n] end return _draftRows(s, n, a) end\n"
    )


def with_shim(module: str, shim: str) -> str:
    text = open(f"draft-{module}.txt", encoding="utf-8").read()
    anchor = "local T = require('Module:GameTable')\n"
    assert text.count(anchor) >= 1, module
    return text.replace(anchor, anchor + shim, 1)


def parse(text: str, title: str, module: str, body: str) -> str:
    html = w.rendered_with(title, text, f"Module:{module}", body, "Scribunto")
    bad = [one for one in ("class=\"error\"", "scribunto-error", "<pre", "{{", "}}") if one in html]
    plain = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html))
    print(f"== {title} / Module:{module}: problems {bad}")
    for found in re.finditer(r"\{\{|\}\}", html):
        print("    braces at:", html[max(0, found.start() - 90):found.start() + 4].replace("\n", " "))
    return plain


def show(plain: str, needle: str, span: int = 260) -> None:
    at = plain.find(needle)
    print("   ", plain[max(0, at - 40):at + span] if at >= 0 else f"(no {needle!r})")


which = sys.argv[1:] or ["arcade", "divinity", "worlds", "sources"]
if "arcade" in which:
    body = with_shim("Module_Arcade", rows_shim("Arcade", "Arcade-data.json", ["buckets", "odds"]))
    plain = parse("{{#invoke:Arcade|buckets}}\n{{#invoke:Arcade|odds}}", "Arcade", "Arcade", body)
    show(plain, "BallJoePickle", 200)
    show(plain, "shows 18%", 120)
    print("    tabs:", [one for one in ("White", "Copper", "Silver", "Gold", "Dementia", "Dreadlo", "Godshard") if one in plain])
if "divinity" in which:
    body = with_shim("Module_Divinity", rows_shim("Divinity", "Divinity-data.json", ["godRanks"]))
    plain = parse("{{#invoke:Divinity|godRanks}}", "Divinity", "Divinity", body)
    print("   ", plain[:1400])
if "worlds" in which:
    text = "\n".join("{|\n{{#invoke:Worlds|area|Area=" + one + "}}\n|}" for one in
                     ("Bamboo Laboredge", "Plastic Basin", "Coralcave Perimeter", "Pirate Mess Hall", "Dreadnaught Chamber", "Lightway Path"))
    plain = parse(text, "Worlds", "Worlds", open("draft-Module_Worlds.txt", encoding="utf-8").read())
    print("    lock rows:", re.findall(r"with (\d+) characters", plain))
if "sources" in which:
    data = json.load(open(ROOT + "ItemSource-data.json", encoding="utf-8"))["sources"]
    mine = [one for one in data if one.get("kind") == "Arcade" and one.get("item") == "BallJoePickle"]
    rows = [{"Kind": "Arcade", "Reference": one["reference"], "SourceName": one.get("name", ""), "Page": "",
             "Quantity": str(one.get("quantity", "")), "Chance": str(one.get("chance", "")), "NamedBy": one.get("namedBy", "")}
            for one in mine]
    shim = ("\nlocal _cargo = mw.ext.cargo.query\n"
            f"local ARCADE = mw.text.jsonDecode([==[{json.dumps(rows)}]==])\n"
            "mw.ext.cargo.query = function(t, f, a) local got = _cargo(t, f, a)\n"
            "  if t == 'ItemSourceData' and a and a.where and a.where:find('BallJoePickle', 1, true) then\n"
            "    for _, one in ipairs(ARCADE) do got[#got + 1] = one end end\n  return got end\n")
    body = with_shim("Module_ItemSources", shim)
    plain = parse("{{ItemSources}}", "BallJoePickle", "ItemSources", body)
    show(plain, "Arcade (", 200)
