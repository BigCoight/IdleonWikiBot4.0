-- Module:WeeklyBattles: lays out the tables of Module:WeeklyBattles/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:WeeklyBattles|<table>}}. The tables: tasks, actions, trophies, items.

local T = require('Module:GameTable')

local layout = {}

layout.tasks = {
    caption = 'List Of Possible Tasks',
    collapsed = true,
    columns = {
        { kind = 'text', head = 'Task', id = 'task', field = 'text' },
        {
            kind = 'text',
            head = 'Description',
            id = 'description',
            field = 'requirement',
            fill = { ['{'] = { kind = 'amount', field = 'level' } },
            -- A task counting digits: the smallest count the game reads as that many.
            ['then'] = { { kind = 'number', field = 'least', commas = true, empty = '', before = ' (', after = '+)' } },
        },
    },
}

layout.actions = {
    caption = 'List Of Possible {type_caption} Actions',
    columns = {
        {
            kind = 'text',
            head = 'Action',
            id = 'action',
            field = 'text',
            fill = { ['{'] = { kind = 'plain', field = 'amount' } },
        },
    },
}

layout.trophies = {
    caption = 'Weekly Bosses',
    form = 'table',
    footer_form = 'small',
    title = false,
    style = 'text-align:center',
    footer = { value = 'footer' },
    columns = {
        {
            kind = 'spread',
            id = 'd',
            field = 'pays',
            each = { kind = 'amount' },
            heads = { value = 'd_heads' },
        },
    },
}

layout.items = {
    caption = 'Item Rewards',
    columns = {
        {
            kind = 'choose',
            head = 'Item',
            id = 'item',
            by = { field = 'item_kind' },
            kinds = {
                item = { kind = 'item', field = 'item' },
                name = { kind = 'plain', field = 'name' },
                talent = {
                    kind = 'picture', field = 'book_file', size = 36, link = { field = 'talent_link' },
                    ['then'] = { { kind = 'link', field = 'talent', to = { field = 'talent_link' }, before = ' ' } },
                },
            },
        },
        {
            kind = 'amount',
            head = 'Price',
            id = 'price',
            field = 'cost',
            after = 'x {{Icons|Trophie|text=Trophies}}',
        },
        {
            kind = 'text',
            head = 'Description',
            id = 'text',
            field = 'text',
            ['then'] = {
                { kind = 'plain', before = "<br>''", after = "''", noted = { note = 'also' } },
                {
                    kind = 'list',
                    field = 'picks',
                    before = '<div class="mw-collapsible mw-collapsed"><small>Which type, by progress</small><div class="mw-collapsible-content">',
                    after = '</div></div>',
                    each = {
                        kind = 'plain',
                        field = 'when',
                        ['then'] = {
                            { kind = 'plain', field = 'map', bold = true },
                            {
                                kind = 'list',
                                field = 'icons',
                                before = ': ',
                                each = {
                                    kind = 'picture',
                                    id = 'icon',
                                    field = 'icon_file',
                                    size = 24,
                                    link = { field = 'item' },
                                    params = { field = 'caption' },
                                },
                                sep = ' ',
                            },
                        },
                    },
                    sep = '<br>',
                },
            },
        },
    },
}

local p = T.subject('WeeklyBattles', layout)

-- The module's own functions, drawing no table of the data page.
local notes

local function reader()
    notes = notes or T.notes('Data:Weekly Battles Notes')
    return notes
end

-- {{WeeklyBoss/Req}}'s keys, by the task's place in the game's list from 0:
-- a to w, then y and z. The template has no x; its keys name the Req Icon pictures.
local REQUIREMENT_KEYS = 'abcdefghijklmnopqrstuvwyz'

--- Every boss as its {{WeeklyBoss}} box, one tab each.
function p.bosses(frame)
    local tabs = {}
    for _, one in ipairs(T.rows('WeeklyBattles', 'bosses')) do
        local requires = {}
        for _, at in ipairs(one.requires) do
            requires[#requires + 1] = '{{WeeklyBoss/Req|' .. REQUIREMENT_KEYS:sub(at + 1, at + 1) .. '}}'
        end
        tabs[#tabs + 1] = { name = one.name, body = frame:preprocess('{{WeeklyBoss|name=' .. one.name ..
            '\n|requirements=' ..
            -- Plain figures: the box computes each difficulty's health from them.
            table.concat(requires) .. '\n|health=' .. T.figure(one.health) .. '\n|healthmulti=' ..
            T.figure(one.healthMulti) .. '\n}}') }
    end
    return T.tabs(frame, { tabs = tabs })
end

--- The shop's UI skins, each with its preview on hover ({{UI/row}}). A row
--- the game does not sell is the wiki's: a note `ui|before <name>|raw=`.
function p.ui(frame)
    local out = { '{{UI/header}}' }
    local notes = reader()
    for _, one in ipairs(T.rows('WeeklyBattles', 'shop')) do
        if one.section == 'UI' then
            local before = notes.get('ui', 'before ' .. one.name)
            if before and before.raw and before.raw ~= '' then out[#out + 1] = before.raw end
            out[#out + 1] = '{{UI/row|' .. one.name .. '|' .. T.amount(one.cost) .. '}}'
        end
    end
    out[#out + 1] = '|}'
    for _, line in ipairs(notes.problems('ui')) do out[#out + 1] = line end
    return frame:preprocess(table.concat(out, '\n'))
end

return p