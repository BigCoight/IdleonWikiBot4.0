"""Read-only: batch 3's modules whose declared tables leave functions in Lua, cut to
those functions from their live text, written to kept_<Name>.lua beside this file.

    python .claude/scratch/W34/kept_modules3.py

Each keeps its data line, says which tables are declared and why each kept
function is not; publish_batch.py finish saves these in place of a pointer.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

HERE = Path(__file__).parent
w = Wiki(DEFAULT_API)


def cut(text: str, start: str, end: str) -> str:
    """The text without the run from the line starting `start` to the line before the one starting `end`."""
    at = text.index(start)
    stop = text.index(end, at)
    return text[:at] + text[stop:]


def header(text: str, new: str) -> str:
    """The module with its opening comment block replaced."""
    body = text[text.index("\nlocal data"):]
    return new.rstrip("\n") + "\n" + body


anvil = w.read("Module:Anvil") or ""
anvil = cut(anvil, "function p.tab(frame)", "return p")
anvil = header(anvil, """-- Draws the anvil's tab picker and recipe templates, and answers other modules'
-- questions about recipes, from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Anvil/data.json and is written by the bot from the
-- game's own lists and code. Do not edit that page: the next run replaces it.
-- This module is safe to edit -- it is presentation.
--
-- A tab's recipes are declared on the data page and drawn by Module:GameTable
-- (#invoke:GameTable|table|Anvil|tab|tab=<n>). These stay here, being no
-- table rows:
-- p.picker      the row of tab pictures, each linking to its tab's page
-- p.itemDisplay an item's recipe for its page, through {{ForgeSlot/itemdisplay}} (item=)
-- p.forgeRows   {{ForgeSlot/row}} for each recipe whose item contains match=,
--               in tab order (the Smithing page's anvil tab recipes)
-- p.eachItem    a template once per recipe item, its name as Item= (Data:RecipeDetails)
-- and these are read by other modules (Module:SourcesQuery, Module:Usedin,
-- Module:QuestItems, Module:RecipeDetails/data):
-- p.smithed     (Lua) whether an item has an anvil recipe
-- p.recipeFrom  (Lua) an item's recipe sources as plain links, '' where none is known
-- p.usedIn      (Lua) the recipes that cost an item: { {item=, quantity=}, ... }, by item
-- p.costs       (Lua) every recipe's costs by item: { [item] = { {item=, quantity=} } }
""")
(HERE / "kept_Anvil.lua").write_text(anvil, encoding="utf-8")

lab = w.read("Module:Laboratory") or ""
lab = cut(lab, "function p.nodes(frame)", "-- A ring centred on (x, y)")
lab = header(lab, """-- Draws the Laboratory's mainframe board from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Laboratory/data.json and is written by the bot from
-- the game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation.
--
-- The nodes, jewels and chips are declared on the data page and drawn by
-- Module:GameTable (#invoke:GameTable|table|Laboratory|<table>). This stays
-- here, being a picture laid out by position, not table rows:
-- p.board   the mainframe board: every node and jewel at its place, named on
--           hover and linking to its row, with the fixed connection ranges and
--           the ring the screen draws
""")
lab = lab.replace("local T = require('Module:GameTable')\n", "")
(HERE / "kept_Laboratory.lua").write_text(lab, encoding="utf-8")

wind = w.read("Module:WindWalker") or ""
wind = cut(wind, "local function reader()", "-- A world's name compared without case")
wind = header(wind, """-- Draws the Wind Walker's Tempest drop tiles from the data IdleonWikiBot publishes.
--
-- The data lives at Module:WindWalker/data.json and is written by the bot from
-- the game's own lists and code. Do not edit that page: the next run replaces
-- it. This module is safe to edit -- it is presentation.
--
-- The abominations and the Compass tabs are declared on the data page and drawn
-- by Module:GameTable (#invoke:GameTable|table|WindWalker|<table>). These stay
-- here, being no table rows:
-- p.drops       one world's fighting monsters as tiles, each with what it drops
--               in Tempest Form (world=Blunder Hills ...), by coins as the game
--               keys them; also= names monsters on no map (bosses) the page
--               shows there, except= monsters the page leaves out
-- p.medallion   the medallion's chance on one world's maps, as a line
""")
wind = wind.replace("local PerLevel = require('Module:PerLevel')\n", "")
wind = re.sub(r"\nlocal notes\n", "\n", wind)
(HERE / "kept_WindWalker.lua").write_text(wind, encoding="utf-8")

trapping = """-- Draws a trap's box types on its item page, through Module:GameTable, from the
-- data IdleonWikiBot publishes.
--
-- The data lives at Module:Trapping/data.json and is written by the bot from
-- the game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation.
--
-- The Trapping page's box types (boxes) and a trap's (trap, item=<internal
-- name>) are declared on the data page and drawn by Module:GameTable. These
-- stay here, Module:ItemSections reading them on every item page:
-- p.forItem(item)  a trap's table for its item page; nil for an item that is no trap
-- p.item           the same, {{#invoke:Trapping|item|item=<internal name>}}

local data = mw.loadJsonData('Module:Trapping/data.json')

local p = {}

--- The table for a trap item's page, or nil for an item that is no trap: the box
--- types it can choose, 1 to its own, and a line saying whether it adds its own.
function p.forItem(item, frame)
    if not data.traps[item] then return nil end
    frame = frame or mw.getCurrentFrame()
    return require('Module:GameTable').table(frame:newChild { title = 'Module:GameTable',
        args = { 'Trapping', 'trap', item = item, caption = 'Trap Data' } })
end

--- {{#invoke:Trapping|item|item=<internal name>}}: p.forItem, for a page.
function p.item(frame)
    return p.forItem(frame.args.item or frame.args[1] or '', frame) or ''
end

return p
"""
(HERE / "kept_Trapping.lua").write_text(trapping, encoding="utf-8")

for name in ("Anvil", "Laboratory", "WindWalker", "Trapping"):
    # The revision each was cut from: the finish refuses a page that has moved since.
    revid = w.revisions([f"Module:{name}"])[f"Module:{name}"].revid
    (HERE / f"kept_{name}.rev").write_text(str(revid), encoding="utf-8")
    print(name, len((HERE / f"kept_{name}.lua").read_text(encoding="utf-8")), "bytes, cut from rev", revid)
