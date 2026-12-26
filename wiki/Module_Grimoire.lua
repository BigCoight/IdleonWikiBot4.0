-- Module:Grimoire: lays out the tables of Module:Grimoire/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Grimoire|<table>}}. The tables: upgrades.

local T = require('Module:GameTable')

local layout = {}

layout.upgrades = {
    caption = 'All Grimoire upgrades',
    max_level = 'max_level',
    columns = {
        { kind = 'picture', head = 'Image', id = 'image', field = 'image_file' },
        { kind = 'plain', head = 'Name', id = 'name', field = 'shown' },
        {
            kind = 'text',
            head = 'Bonus',
            id = 'bonus',
            field = 'text',
            without_totals = true,
            fill = {
                ['{'] = { kind = 'perLevel', field = 'per_level' },
                ['}'] = { kind = 'perLevel', field = 'per_level', before = '(1 + ', after = ')', scale = 0.01 },
            },
            under = { { kind = 'plain', field = 'capNote', small = true, italic = true } },
        },
        {
            kind = 'costs',
            head = 'Bone Type',
            card = 'chips',
            id = 'bone',
            formula = { field = 'cost_formula' },
            max = { field = 'max_level' },
            unit = { field = 'cost_unit' },
            note = 'Before discounts.',
            today = {
                kind = 'template',
                id = 'bone_icon',
                template = 'Icons',
                args = { '{cost_icon}' },
                named = { text = '{cost_name}' },
            },
        },
        { kind = 'amount', head = 'Upg To Unlock', id = 'requires', field = 'requires' },
        { kind = 'amount', head = 'Max level', id = 'max', field = 'max_level', empty = '' },
        { kind = 'note', head = 'Notes', id = 'note' },
    },
}

return T.subject('Grimoire', layout)
