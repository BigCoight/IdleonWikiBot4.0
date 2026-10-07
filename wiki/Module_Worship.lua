-- Module:Worship: lays out the tables of Module:Worship/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Worship|<table>}}. The tables: prayers, totems, towers, ranks, sizes.

local T = require('Module:GameTable')

local layout = {}

layout.prayers = {
    caption = 'Prayers',
    max_level = 'max_level',
    min_level = 1,
    columns = {
        {
            kind = 'template',
            head = 'Wave Unlocked',
            id = 'wave',
            ['then'] = { { kind = 'number', field = 'wave', before = ' ', format = '%.0f' } },
            template = 'Icons',
            args = { '{soul}' },
            named = {},
        },
        {
            kind = 'picture',
            head = 'Prayer',
            id = 'prayer',
            field = 'prayer_file',
            size = 30,
            link = { field = 'anchor' },
            ['then'] = { { kind = 'link', field = 'name', before = ' ', to = { field = 'anchor' } } },
        },
        {
            kind = 'text',
            head = 'Bonus',
            id = 'bonus',
            field = 'bonus',
            bold_fills = true,
            fill = { ['{'] = { kind = 'perLevel', field = 'bonus_curve' } },
        },
        { kind = 'plain', head = 'Range', id = 'bonusRange', field = 'bonus_range', empty = '&mdash;' },
        {
            kind = 'text',
            head = 'Curse',
            id = 'curse',
            field = 'curse',
            bold_fills = true,
            fill = { ['{'] = { kind = 'perLevel', field = 'curse_curve' } },
        },
        { kind = 'plain', head = 'Range', id = 'curseRange', field = 'curse_range', empty = '&mdash;' },
    },
}

layout.totems = {
    caption = 'Totems',
    columns = {
        { kind = 'plain', head = 'Name', id = 'name', field = 'default_name', noted = { note = 'totem' } },
        {
            kind = 'picture',
            head = 'Img',
            id = 'image',
            field = 'image_file',
            noted = { note = 'totem', format = '{}_Totem.gif' },
            link = false,
        },
        {
            kind = 'number',
            head = 'Skill Req',
            id = 'level',
            field = 'level',
            align = 'center',
            format = '%d',
        },
        {
            kind = 'number',
            head = 'Charge Req',
            id = 'charge',
            field = 'charge',
            align = 'center',
            format = '%d',
        },
        { kind = 'item', head = 'Reward', id = 'soul', field = 'soul', align = 'center' },
        { kind = 'area', head = 'Area', id = 'area', field = 'area', align = 'center' },
    },
}

layout.towers = {
    caption = 'Towers',
    columns = {
        { kind = 'plain', head = ' ', id = 'name', field = 'name' },
        { kind = 'picture', head = ' ', id = 'image', field = 'image_file', link = false },
        { kind = 'text', head = 'Description', id = 'text', field = 'text' },
        {
            kind = 'list',
            head = 'Base Cost',
            id = 'materials',
            field = 'materials',
            each = { kind = 'item' },
            sep = '<br>',
        },
        {
            kind = 'list',
            head = 'Traits',
            id = 'traits',
            field = 'traits',
            each = {
                kind = 'text',
                field = 'text',
                fill = { ['{'] = { kind = 'number', field = 'value', format = '%.10g' } },
            },
            sep = '<br>',
        },
    },
}

layout.ranks = {
    caption = 'Enemy Rank',
    style = 'text-align: center;',
    columns = {
        { kind = 'plain', head = 'Ranks', id = 'name', field = 'name' },
        { kind = 'picture', head = 'Skulls', id = 'skull', field = 'skull_file', size = 45 },
        { kind = 'amount', head = 'Health Scaling', id = 'health', field = 'health', before = 'x' },
    },
}

layout.sizes = {
    caption = 'Enemy Size',
    style = 'text-align: center; width:100%;',
    columns = {
        { kind = 'plain', head = 'Size', id = 'name', field = 'name' },
        { kind = 'note', head = 'Speed', id = 'speed' },
        { kind = 'amount', head = 'Health', id = 'health', field = 'health', before = 'x' },
        { kind = 'note', head = 'Notes', id = 'notes' },
    },
}

return T.subject('Worship', layout)
