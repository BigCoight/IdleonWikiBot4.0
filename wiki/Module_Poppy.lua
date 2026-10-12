-- Module:Poppy: lays out the tables of Module:Poppy/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Poppy|<table>}}. The tables: upgrades, tarUpgrades, bonuses, megas.

local T = require('Module:GameTable')

local layout = {}

layout.upgrades = {
    caption = 'Upgrades',
    columns = {
        { kind = 'picture', head = 'colspan="2" | Upgrade', id = 'image', field = 'image_file' },
        { kind = 'plain', field = 'name' },
        {
            kind = 'text',
            head = 'Effect',
            id = 'effect',
            field = 'text',
            fill = {
                ['{'] = { kind = 'perLevel', field = 'per_level' },
                [']'] = { kind = 'perLevel', field = 'per_level', before = '(1 + ', after = ')', scale = 0.01 },
                ['~'] = {
                    kind = 'perLevel',
                    field = 'per_level',
                    before = '100 × (1 − 1 ÷ (1 + ',
                    after = ' ÷ 100))',
                },
            },
            costs = { kind = 'costs', formula = { field = 'cost_formula' }, note = 'Before discounts.' },
        },
    },
}

layout.tarUpgrades = {
    caption = 'Tar Fish Upgrades',
    columns = {
        { kind = 'picture', head = 'colspan="2" | Upgrade', id = 'image', field = 'image_file' },
        { kind = 'plain', field = 'name' },
        {
            kind = 'text',
            head = 'Effect',
            id = 'effect',
            field = 'text',
            fill = {
                ['{'] = { kind = 'perLevel', field = 'per_level' },
                [']'] = { kind = 'perLevel', field = 'per_level', before = '(1 + ', after = ')', scale = 0.01 },
                ['~'] = {
                    kind = 'perLevel',
                    field = 'per_level',
                    before = '100 × (1 − 1 ÷ (1 + ',
                    after = ' ÷ 100))',
                },
            },
            costs = { kind = 'costs', formula = { field = 'cost_formula' }, note = 'Before discounts.' },
        },
    },
}

layout.bonuses = {
    caption = 'Bonuses from Poppy',
    columns = {
        { kind = 'picture', head = 'Image', id = 'image', field = 'image_file' },
        {
            kind = 'text',
            head = 'Bonus per Level',
            id = 'bonus',
            field = 'bonus',
            fill = { ['{'] = { kind = 'amount', field = 'amount' } },
        },
    },
}

layout.megas = {
    caption = 'Megafish',
    columns = {
        { kind = 'picture', head = 'colspan="2" | Megafish', id = 'image', field = 'image_file' },
        { kind = 'plain', field = 'name' },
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

return T.subject('Poppy', layout)