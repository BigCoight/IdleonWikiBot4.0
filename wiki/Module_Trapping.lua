-- Module:Trapping: lays out the tables of Module:Trapping/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Trapping|<table>}}. The tables: boxes, trap.

local T = require('Module:GameTable')

local layout = {}

layout.boxes = {
    caption = 'Trap Box Efficiency',
    form = 'upgrade',
    columns = {
        {
            kind = 'picture',
            head = 'Image',
            id = 'image',
            field = 'image_file',
            role = 'image',
            link = { field = 'name' },
        },
        { kind = 'link', head = 'Box', id = 'name', field = 'name' },
        { kind = 'plain', head = 'Multiplies', id = 'kind', field = 'multiplies', chip = 'small' },
        {
            kind = 'tiers',
            head = 'Tiers',
            id = 'text',
            field = 'tiers',
            role = 'long',
            slider = { field = 'slider' },
            label = 'tierName',
            picks = { { 'Time', 'time' } },
            amounts = { { 'Qty', 'qty', 'qtyRate' }, { 'EXP', 'xp', 'xpRate' }, { 'Shiny', 'shiny', 'shinyRate' } },
        },
    },
}

layout.trap = {
    caption = 'Trap Data',
    form = 'upgrade',
    footer_form = 'lines',
    footer = '{trap_line}',
    columns = {
        {
            kind = 'picture',
            head = 'Image',
            id = 'image',
            field = 'image_file',
            role = 'image',
            link = { field = 'name' },
        },
        { kind = 'link', head = 'Box', id = 'name', field = 'name' },
        { kind = 'plain', head = 'Multiplies', id = 'kind', field = 'multiplies', chip = 'small' },
        { kind = 'plain', head = 'Trap', id = 'added', field = 'added', chip = 'small' },
        {
            kind = 'tiers',
            head = 'Tiers',
            id = 'text',
            field = 'tiers',
            role = 'long',
            slider = { field = 'slider' },
            label = 'tierName',
            picks = { { 'Time', 'time' } },
            amounts = { { 'Qty', 'qty', 'qtyRate' }, { 'EXP', 'xp', 'xpRate' }, { 'Shiny', 'shiny', 'shinyRate' } },
        },
    },
}

local p = T.subject('Trapping', layout)

-- The module's own functions, drawing no table of the data page.
local data = mw.loadJsonData('Module:Trapping/data.json')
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
