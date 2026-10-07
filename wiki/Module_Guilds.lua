-- Module:Guilds: lays out the tables of Module:Guilds/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Guilds|<table>}}. The tables: summary, tasks, giftbox.

local T = require('Module:GameTable')

local layout = {}

layout.summary = {
    caption = 'Guild Bonuses',
    collapsible = true,
    sortable = true,
    columns = {
        { kind = 'picture', head = 'Icon', id = 'icon', field = 'icon_file', align = 'center', size = 50 },
        { kind = 'plain', head = 'Bonus', id = 'name', field = 'name', align = 'center' },
        { kind = 'amount', head = 'MaxLvl', id = 'max', field = 'max_level', align = 'center' },
        {
            kind = 'text',
            head = 'Effect',
            id = 'effect',
            field = 'effect_text',
            fill = {
                ['{'] = { kind = 'perLevel', field = 'curve' },
                ['}'] = { kind = 'perLevel', field = 'inverse_curve' },
                [']'] = { kind = 'perLevel', field = 'members_curve' },
            },
        },
        {
            kind = 'plain',
            head = 'Req',
            id = 'needs',
            field = 'needs',
            empty = 'None',
            align = 'center',
            ['then'] = { { kind = 'number', field = 'needs_level', before = ', Level ', format = '%.10g' } },
        },
    },
}

layout.tasks = {
    collapsible = true,
    sortable = true,
    style = 'width:75%;',
    columns = {
        { kind = 'plain', head = 'style="width:10%"|Task', id = 'task', field = 'name' },
        { kind = 'amount', head = 'style="width:5%"|Objective', id = 'objective', field = 'objective' },
        { kind = 'amount', head = 'style="width:5%"|GP', id = 'gp', field = 'gp' },
        { kind = 'note', head = 'style="width:20%"|Notes', id = 'notes' },
        { kind = 'note', head = 'style="width:5%"|Rotates', id = 'rotates' },
    },
}

layout.giftbox = {
    caption = 'Guild Giftboxes',
    collapsible = true,
    sortable = true,
    columns = {
        { kind = 'plain', head = 'Item Type', id = 'type', field = 'type' },
        { kind = 'item', head = 'Name', id = 'item', field = 'item' },
        {
            kind = 'choose',
            head = 'Quantity',
            id = 'quantity',
            by = { field = 'quantity_kind' },
            kinds = {
                one = { kind = 'amount', field = 'quantity', after = '&times;' },
                range = {
                    kind = 'amount',
                    field = 'low',
                    ['then'] = { { kind = 'amount', field = 'high', before = '~', after = '&times;' } },
                },
            },
        },
        { kind = 'chance', head = 'Chance', id = 'chance', field = 'chance' },
        { kind = 'note', head = 'Notes', id = 'note' },
    },
}

local p = T.subject('Guilds', layout)

-- The module's own functions, drawing no table of the data page.
local data = mw.loadJsonData('Module:Guilds/data.json')
local function figure(value)
    return value and string.format('%.10g', value) or ''
end

-- The box's parameters, in the order the calls write them. A TableNote argument
-- named after one replaces it.
local PARAMS = { 'name', 'bonus', 'X1', 'X2', 'form', 'mlvl', 'gbR', 'gbRLvl', 'baseC', 'incC' }

function p.bonuses(frame)
    local notes = T.notes('Data:Guilds Notes')
    local out = {}
    for _, one in ipairs(data.bonuses) do
        local values = {
            -- The box fills { with its calculated value; the game writes some of
            -- these values as }, which the box would show as it stands.
            name = one.name, bonus = (one.text:gsub('}', '{')), X1 = figure(one.x1), X2 = figure(one.x2), form = one.form or '',
            mlvl = figure(one.maxLevel), gbR = one.needs, gbRLvl = one.needs and figure(one.needsLevel) or nil,
            baseC = figure(one.baseCost), incC = figure(one.costIncrease),
        }
        local note = notes.get('bonuses', one.name) or {}
        local call = { '{{guildbonus' }
        for _, param in ipairs(PARAMS) do
            local value = (note[param] and note[param] ~= '') and note[param] or values[param]
            if value then call[#call + 1] = param .. '=' .. value end
        end
        out[#out + 1] = table.concat(call, '\n|') .. '\n}}'
    end
    for _, line in ipairs(notes.problems('bonuses')) do out[#out + 1] = line end
    local text = table.concat(out, '\n')
    if frame.args.raw == '1' then return text end
    return frame:preprocess(text)
end

return p
