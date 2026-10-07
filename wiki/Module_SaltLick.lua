-- Module:SaltLick: lays out the tables of Module:SaltLick/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:SaltLick|<table>}}. The tables: upgrades.

local T = require('Module:GameTable')

local layout = {}

layout.upgrades = {
    caption = 'Salt Lick Upgrades',
    max_level = 'max_level',
    classes = 'Building',
    columns = {
        {
            kind = 'text',
            head = 'Description',
            id = 'text',
            field = 'text',
            fill = { ['{'] = { kind = 'perLevel', field = 'per_level' } },
        },
        { kind = 'item', head = 'Material', id = 'material', field = 'material' },
        {
            kind = 'costs',
            head = 'Total Cost',
            id = 'cost',
            formula = { field = 'cost_formula' },
            max = { field = 'max_level' },
            unit = { field = 'cost_unit' },
            today = { kind = 'amount', field = 'total_cost' },
        },
        {
            kind = 'perLevel',
            head = 'Bonus',
            id = 'bonus',
            field = 'per_level',
            before = '+',
            after = { field = 'unit' },
            under = {
                {
                    kind = 'number',
                    field = 'max_bonus',
                    before = '+',
                    after = { field = 'max_after' },
                    format = '%.10g',
                },
            },
        },
        { kind = 'amount', head = 'Max Level', id = 'max', field = 'max_level' },
    },
}

return T.subject('SaltLick', layout)
