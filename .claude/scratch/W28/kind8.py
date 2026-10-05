"""Calculators, set 8: a quantity box on each Tome line.

`drafts.py --kind 8`, `render_rows.py 8` and `publish_kind.py 8 ...` read this.
Nothing here is sent to the wiki.

The Tome's lines are drawn from Cargo by Template:TomeTable/row, which calls a
new Module:Tome function with the row's NameKey: a box for the player's
quantity and the line's points at it, from the bot's formula. The Cargo table
and its declaration are unchanged.
"""

from __future__ import annotations

from idleonwikibot.core.wiki.subjects import tome

TM_COUNT_OLD = """function p.count()"""
TM_COUNT_NEW = """-- A line's points at a quantity, for Template:TomeTable/row: a box for how much
-- of the line's metric the player has, and the points the Tome gives for it,
-- from the bot's formula (the game's TomePTS).
function p.points(frame)
    local key = frame.args[1]
    for _, one in ipairs(data.lines) do
        if one.nameKey == key and one.pointsFormula then
            return T.levelGroup({ name = 'tome' .. tostring(one.position), minLevel = 0, digits = 8,
                placeholder = 'Qty', body = T.costs({ formula = one.pointsFormula, format = 'full',
                    lines = { { 'Points', 'next' } } }) })
        end
    end
    return ''
end

function p.count()"""

GT_PLACEHOLDER_OLD = """        '" data-calculator-type="number" data-calculator-placeholder="Lv" data-calculator-min="' .."""
GT_PLACEHOLDER_NEW = """        '" data-calculator-type="number" data-calculator-placeholder="' .. (row.placeholder or 'Lv') ..
        '" data-calculator-min="' .."""
GT_GROUP_DOC_OLD = """---   digits    how many digits the box shows (default: the max level's, else 3)"""
GT_GROUP_DOC_NEW = """---   digits    how many digits the box shows (default: the max level's, else 3)
---   placeholder  what the empty box reads (default 'Lv'): 'Qty' for a quantity"""

DRAFTS_BY_TITLE: dict[str, list[tuple[str, str]]] = {
    "Module:Tome": [(TM_COUNT_OLD, TM_COUNT_NEW)],
    "Module:GameTable": [(GT_PLACEHOLDER_OLD, GT_PLACEHOLDER_NEW), (GT_GROUP_DOC_OLD, GT_GROUP_DOC_NEW)],
}

PAGES: dict[str, tuple[str, object]] = {}
#: Sandbox pages rendered by render_rows.py, not render_drafts.py.
SANDBOX_EXTRA = ["The Tome"]
#: render_rows.py: the article, its row template, the module the row calls and its data.
ROW_RENDER = {
    "article": "The Tome", "row": "Template:TomeTable/row", "module": "Module:Tome",
    "call": "{{#invoke:Tome|points|{{{NameKey|}}}}}", "builder": tome.tome_data,
}

MODULES = [
    ("Module:GameTable", "levelGroup: `placeholder`, what the empty box reads."),
    ("Module:Tome", "points: a line's quantity box and its points at that quantity, for the Tome's table rows."),
]
DataEntry = tuple[str, ...] | tuple[object, ...]
DATA: dict[str, DataEntry] = {
    "Module:Tome/data.json": ("tome", "tome_data", "lines", {"pointsFormula"}, set()),
}

TR_OLD = """<td>{{{TotalValue|}}}</td>"""
TR_NEW = """<td>{{{TotalValue|}}}{{#invoke:Tome|points|{{{NameKey|}}}}}</td>"""
ARTICLES = {"Template:TomeTable/row": [(TR_OLD, TR_NEW)]}
ARTICLE_NOTES = {"Template:TomeTable/row": "each line gets a quantity box and its points at that quantity"}
