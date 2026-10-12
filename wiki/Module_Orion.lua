-- Module:Orion: lays out the tables of Module:Orion/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Orion|<table>}}. The tables: upgrades, bonuses, megas.

local T = require('Module:GameTable')

local layout = {}

layout.upgrades = {
    caption = 'Upgrades',
    columns = {
        { kind = 'picture', head = 'Image', id = 'image', field = 'image_file' },
        { kind = 'plain', head = 'Name', id = 'name', field = 'name' },
        { kind = 'amount', head = 'Feathers to Unlock', id = 'unlock', field = 'unlock' },
        {
            kind = 'text',
            head = 'Bonus Per Level',
            id = 'effect',
            field = 'text',
            fill = {
                ['}'] = { kind = 'perLevel', field = 'fill_per_level' },
                ['@'] = {
                    kind = 'perLevel',
                    field = 'discount_per_level',
                    before = '100 × (1 − 1 ÷ (1 + ',
                    after = ' ÷ 100))',
                },
                ['{'] = { kind = 'plain', field = 'restart' },
            },
            costs = { kind = 'costs', formula = { field = 'cost_formula' }, note = 'Before discounts.' },
        },
    },
}

layout.bonuses = {
    caption = 'Bonuses of Orion',
    columns = {
        { kind = 'picture', head = 'Image', id = 'image', field = 'image_file' },
        {
            kind = 'text',
            head = 'Stat Bonus per Upgrade',
            id = 'bonus',
            field = 'bonus',
            fill = { ['{'] = { kind = 'amount', field = 'amount' } },
        },
    },
}

layout.megas = {
    caption = 'Megafeathers',
    columns = {
        { kind = 'picture', head = 'Image', id = 'image', field = 'image_file' },
        { kind = 'plain', head = 'Name', id = 'name', field = 'name' },
        {
            kind = 'text',
            head = 'Description',
            id = 'effect',
            field = 'description',
            fill = { ['{'] = { kind = 'amount', field = 'repeat_first' } },
            under = { { kind = 'amount', field = 'repeat_step', before = "''Each further Great Mega Reset adds +''",
                after = "''x''", empty = '' } },
        },
    },
}

return T.subject('Orion', layout)