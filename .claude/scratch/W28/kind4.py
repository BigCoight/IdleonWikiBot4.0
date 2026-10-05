"""W28's fourth kind: Clamworks' costs on a promotion box (decision 15) and the
Dungeon Items' boxes inside their item boxes (decision 16).

`drafts.py --kind 4`, `render_drafts.py --kind 4` and `publish_kind.py 4 ...`
read this. Nothing here is sent to the wiki.
"""

from __future__ import annotations

from idleonwikibot.core.wiki.subjects import clamworks, dungeon_items

# --- Module:GameTable: a page-wide input and a level box outside a table --------

GT_END_OLD = """
return p"""
GT_END_NEW = """
--- A page-wide input (the GameCalculator gadget's page field): every table's
--- formulas on the page read it by name. It starts at its least value.
---   name      the field's name, as the formulas read it ('promotion')
---   label     shown before the box
---   min, max  its limits (default 0, none)
function p.pageInput(spec)
    local least = string.format('%d', spec.min or 0)
    return "<div class=\\"gt-page-input\\" style=\\"margin:0.5em 0\\"><span class=\\"gt-level\\">'''" .. spec.label ..
        "''' <span class=\\"gtc-field\\" id=\\"gtc-field-" .. spec.name .. '" data-calculator-type="number"' ..
        ' data-calculator-min="' .. least .. '"' ..
        (spec.max and (' data-calculator-max="' .. string.format('%d', spec.max) .. '"') or '') ..
        ' data-calculator-size="4" style="font:inherit;font-weight:bold;color:inherit;background-color:var(--base-1);' ..
        'border:1px solid var(--contrast-3);border-radius:12px;padding:1px 4px 1px 8px;line-height:1.4">' .. least ..
        '</span></span></div>[[Category:Pages using gadget GameCalculator]]'
end

--- A level box with what it drives, for a value drawn outside a table (an item's
--- box): its fills and cost lines compute at the box's level, as a row's do.
---   name      the box's name, lvl<name>
---   maxLevel, minLevel  its limits
---   body      the text the box drives
function p.levelGroup(spec)
    local name = 'lvl' .. tostring(spec.name):gsub('[^%w_]', '_')
    return '<span data-gt-level="' .. name .. '">' .. levelBox(name, spec) .. ' ' .. spec.body .. '</span>' ..
        '[[Category:Pages using gadget GameCalculator]]'
end

return p"""

# --- Module:Clamworks: the promotion box and the cost lines --------------------

CL_ROW_OLD = """        rows[#rows + 1] = { key = name, cells = { name = name, effect = T.text(one.text, clamFill(one)) } }
    end
    return T.draw(frame, { name = 'upgrades', notes = T.notes('Data:Clamworks Notes'), caption = frame.args.caption,
        columns = { { id = 'name', head = 'Upgrade' }, { id = 'effect', head = 'Effect' } }, rows = rows })"""
CL_ROW_NEW = """        -- Typed a level, its cost follows: the bot's formula, at the promotion typed
        -- in the box above the table.
        rows[#rows + 1] = { key = name, cells = { name = name, effect = T.text(one.text, clamFill(one)) ..
            (one.costFormula and T.costs({ formula = one.costFormula,
                note = 'At the promotion above; before discounts.' }) or '') } }
    end
    return T.pageInput({ name = 'promotion', label = 'Promotion' }) ..
        T.draw(frame, { name = 'upgrades', notes = T.notes('Data:Clamworks Notes'), caption = frame.args.caption,
        columns = { { id = 'name', head = 'Upgrade' }, { id = 'effect', head = 'Effect' } }, rows = rows })"""

# --- Module:DungeonItems: a box inside each item box ---------------------------

DI_OLD = """            local values = {
                name = one.name,
                -- { is the item's value at level 1, and the level text's { what
                -- each level adds.
                desc = T.text(one.text, { ['{'] = string.format('%.10g', one.base) }),"""
DI_NEW = """            -- { is the item's value: its level-1 value and what each level adds,
            -- counted from level 1, computed by the item's own level box with its
            -- cost lines (the bot's formula).
            local value = require('Module:PerLevel').text({ kind = 'add', per = one.perLevel, base = one.base,
                offset = -1 })
            local values = {
                name = one.name,
                desc = T.levelGroup({ name = one.name, maxLevel = one.maxLevel, minLevel = 1,
                    body = T.text(one.text, { ['{'] = value }) .. (one.costFormula and
                        T.costs({ formula = one.costFormula, max = one.maxLevel, from = 1 }) or '') }),"""

DRAFTS_BY_TITLE: dict[str, list[tuple[str, str]]] = {
    "Module:GameTable": [(GT_END_OLD, GT_END_NEW)],
    "Module:Clamworks": [(CL_ROW_OLD, CL_ROW_NEW)],
    "Module:DungeonItems": [(DI_OLD, DI_NEW)],
}

#: Article -> (module drafted for it, its data builder).
PAGES = {
    "The Clamworks": ("Module:Clamworks", clamworks.clamworks_data),
    "RNG Items (Purple)": ("Module:DungeonItems", dungeon_items.dungeon_items_data),
}

MODULES = [
    ("Module:GameTable", "pageInput (a page-wide box every table's formulas read by name) and levelGroup (a level "
     "box with what it drives, outside a table)."),
    ("Module:Clamworks", "A Promotion box over the upgrades; each upgrade's cost lines under its effect."),
    ("Module:DungeonItems", "Each item's value through Module:PerLevel, with its own level box and cost lines."),
]
DataEntry = tuple[str, ...] | tuple[object, ...]
DATA: dict[str, DataEntry] = {
    "Module:Clamworks/data.json": ("clamworks", "clamworks_data", "upgrades", {"costFormula"}, set()),
    "Module:DungeonItems/data.json": ("dungeon_items", "dungeon_items_data", "items", {"costFormula"}, set()),
}

DI_CAT_OLD = """    for _, line in ipairs(notes.problems('items')) do out[#out + 1] = line end"""
DI_CAT_NEW = """    for _, line in ipairs(notes.problems('items')) do out[#out + 1] = line end
    -- The gadget loads on pages in its category; a category inside an item's
    -- infobox is dropped, so it is added here, once.
    if #out > 0 then out[#out + 1] = '[[Category:Pages using gadget GameCalculator]]' end"""
DRAFTS_BY_TITLE["Module:DungeonItems"].append((DI_CAT_OLD, DI_CAT_NEW))

#: Articles whose rows go through an infobox template: the sandbox keeps the calls,
#: the module's own call here expanded with raw=1.
RAW = {"RNG Items (Purple)": "{{#invoke:DungeonItems|items|rarity=Epic}}"}

GT_FROM_OLD = """function p.costs(spec)
    local function line(label, what)
        return "<span class=\\"gt-calc-line\\" style=\\"display:block\\">'''" .. label .. ":''' " ..
            '<span class="gt-calc-cost" style="display:inline" data-cost-what="' ..
            what .. '" data-cost-formula="' .. attribute(spec.formula) .. '"' .."""
GT_FROM_NEW = """function p.costs(spec)
    -- Levels below `from` are had without buying them (an item found at level 1):
    -- they cost nothing in what is spent.
    local formula = spec.formula
    if spec.from and spec.from > 0 then
        formula = 'ifless(L, ' .. string.format('%d', spec.from) .. ', 0, ' .. formula .. ')'
    end
    local function line(label, what)
        return "<span class=\\"gt-calc-line\\" style=\\"display:block\\">'''" .. label .. ":''' " ..
            '<span class="gt-calc-cost" style="display:inline" data-cost-what="' ..
            what .. '" data-cost-formula="' .. attribute(formula) .. '"' .."""
GT_FROM_DOC_OLD = """---            1.38 Kx Femur, a quantity before its item
function p.costs(spec)"""
GT_FROM_DOC_NEW = """---            1.38 Kx Femur, a quantity before its item
---   from     the least level, had without buying it: spent counts from it
function p.costs(spec)"""
DRAFTS_BY_TITLE["Module:GameTable"] += [(GT_FROM_DOC_OLD, GT_FROM_DOC_NEW), (GT_FROM_OLD, GT_FROM_NEW)]
