-- Module:SailingShips: lays out the tables of Module:SailingShips/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:SailingShips|<table>}}. The tables: loot, speed, islands, artifacts, captains, slots, frames, chests.

local T = require('Module:GameTable')

local layout = {}

layout.loot = {
    form = 'table',
    class_name = 'wikitable alterrows mw-collapsible mw-collapsed',
    head = false,
    head_rows = { value = 'head_rows' },
    columns = {
        { kind = 'plain', id = 'upgrade', field = 'upgrade_shown' },
        {
            kind = 'spread',
            id = 'ship',
            field = 'costs',
            each = { kind = 'amount', field = 'cost', whole = true },
            heads = { value = 'ship_heads' },
        },
        { kind = 'amount', field = 'value', whole = true },
    },
}

layout.speed = {
    form = 'table',
    class_name = 'wikitable alterrows mw-collapsible mw-collapsed',
    head = false,
    head_rows = { value = 'head_rows' },
    columns = {
        { kind = 'plain', id = 'upgrade', field = 'upgrade_shown' },
        {
            kind = 'spread',
            id = 'ship',
            field = 'costs',
            each = { kind = 'amount', field = 'cost', whole = true },
            heads = { value = 'ship_heads' },
        },
        { kind = 'amount', field = 'value', whole = true },
    },
}

layout.islands = {
    caption = 'Islands',
    collapsible = true,
    title = 'name',
    columns = {
        { kind = 'plain', head = '#', id = 'index', field = 'number' },
        {
            kind = 'plain',
            head = 'Name',
            id = 'name',
            field = 'name',
            noted = {
                note = 'display',
                table = 'Islands',
                key = 'name',
                page = 'Data:Sailing Notes',
                template = 'TableNote',
            },
        },
        {
            kind = 'template',
            head = 'Normal<br/>Treasure',
            id = 'normal',
            template = 'Icons',
            args = { 'Sailing Treasure {normal}' },
            named = {},
        },
        {
            kind = 'template',
            head = 'Rare<br/>Treasure',
            id = 'rare',
            template = 'Icons',
            args = { 'Sailing Treasure {rare}' },
            named = {},
        },
        {
            kind = 'amount',
            head = 'Route Distance<br/>Value',
            id = 'distance',
            field = 'distance',
            whole = true,
        },
        { kind = 'amount', head = 'Cloud Unlock<br/>Value', id = 'cloud', field = 'cloud', whole = true },
        { kind = 'amount', head = 'Captain EXP<br/>Gained', id = 'exp', field = 'exp', whole = true },
        {
            kind = 'list',
            head = 'Possible Relics',
            id = 'relics',
            field = 'relics',
            each = {
                kind = 'template',
                id = 'icons',
                template = 'Icons',
                args = { '{icon}' },
                named = { text = '{name}' },
            },
            sep = ', ',
        },
    },
}

layout.artifacts = {
    caption = 'Artifacts',
    title = 'name',
    group = { field = 'island', title = '{island_heading}', heads = {}, style = 'text-align:center' },
    columns = {
        {
            kind = 'template',
            head = 'Name',
            id = 'name',
            template = 'Icons',
            args = { '{icon}' },
            named = { text = '{name}' },
        },
        {
            kind = 'plain',
            head = 'Main Effect',
            id = 'main',
            field = 'main',
            noted = {
                note = 'display',
                table = 'Artifacts',
                key = 'name',
                page = 'Data:Sailing Notes',
                template = 'TableNote',
            },
            ['then'] = {
                {
                    kind = 'plain',
                    before = ' ',
                    noted = {
                        note = 'note',
                        table = 'Artifacts',
                        key = 'name',
                        page = 'Data:Sailing Notes',
                        template = 'TableNote',
                    },
                },
            },
            under = { { kind = 'plain', field = 'effectNote', small = true, italic = true } },
        },
        {
            kind = 'spread',
            id = 'form',
            field = 'forms',
            each = { kind = 'plain' },
            heads = { 'Ancient', 'Eldritch', 'Sovereign', 'Omnipotent', 'Transcendent', 'Verisimilitude' },
        },
    },
}

layout.captains = {
    caption = 'Captains',
    form = 'table',
    head = false,
    last_row = {
        note = 'display',
        table = 'Captains',
        page = 'Data:Sailing Notes',
        template = 'TableNote',
        row = 'after',
    },
    head_rows = { value = 'head_rows' },
    columns = {
        {
            kind = 'template',
            id = 'icon',
            template = 'Icons',
            args = { 'Captain Effect {index}' },
            named = {},
        },
        {
            kind = 'plain',
            field = 'effect',
            noted = {
                note = 'display',
                table = 'Captains',
                key = 'index',
                page = 'Data:Sailing Notes',
                template = 'TableNote',
            },
        },
        { kind = 'amount', field = 'least', whole = true },
        {
            kind = 'spread',
            field = 'most',
            each = { kind = 'amount', field = 'value', whole = true },
            heads = { '', '', '', '', '', '', '' },
        },
    },
}

layout.slots = {
    caption = 'Slot Unlock Costs',
    form = 'table',
    columns = {
        { kind = 'plain', head = 'Slot:', id = 'what', field = 'what' },
        {
            kind = 'spread',
            id = 's',
            field = 'slots',
            each = { kind = 'amount', field = 'value' },
            heads = { value = 's_heads' },
        },
    },
}

-- Each frame's heading is the level it is drawn from; what else it waits on (a Research grid
-- square, a Menagerie unlock) is a tooltip on the level: 400{{Tooltip|(with its grid square)|*}}.
local function frameHeads()
    local values = T.values('SailingShips', 'frames')
    local out = {}
    for at, level in ipairs(values.f_heads or {}) do
        local note = values.f_notes and values.f_notes[at]
        out[at] = (note and note ~= '') and (level .. '{{Tooltip|(' .. note .. ')|*}}') or level
    end
    return out
end

layout.frames = {
    caption = 'Ships',
    form = 'table',
    columns = {
        { kind = 'plain', head = 'Level', id = 'what', field = 'what' },
        {
            kind = 'spread',
            id = 'f',
            field = 'frames',
            each = {
                kind = 'template',
                id = 'icons',
                template = 'Icons',
                args = { 'Sailing Ship Tier {tier}' },
                named = {},
            },
            heads = frameHeads(),
        },
    },
}

layout.chests = {
    caption = 'Chests',
    form = 'table',
    columns = {
        { kind = 'picture', head = '', id = 'chest', field = 'chest_file' },
        { kind = 'picture', head = 'Name', id = 'name', field = 'name_file' },
        { kind = 'chance', head = 'Base Chance', id = 'chance', field = 'chance' },
    },
}

return T.subject('SailingShips', layout)