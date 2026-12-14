-- Module:ZenithMarket: lays out the tables of Module:ZenithMarket/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:ZenithMarket|<table>}}. The tables: purchases.

local T = require('Module:GameTable')

local layout = {}

layout.purchases = {
    caption = 'Zenith Market',
    max_level = 'max_level',
    columns = {
        { kind = 'name', head = 'Name', id = 'name', field = 'name' },
        {
            kind = 'text',
            head = 'Bonus (per level)',
            id = 'bonus',
            field = 'description',
            fill = {
                ['{'] = { kind = 'perLevel', field = 'bonus_per_level' },
                ['}'] = { kind = 'perLevel', field = 'bonus_per_level', before = '(1 + ', after = ')', scale = 0.01 },
            },
        },
        { kind = 'amount', head = 'Max Level', id = 'max', field = 'max_level' },
        { kind = 'amount', head = 'Cost to unlock', id = 'cost', field = 'unlock_cost' },
        {
            kind = 'costs',
            head = 'Cost to Max',
            card = 'foot',
            id = 'total',
            formula = { field = 'cost_formula' },
            max = { field = 'max_level' },
            today = { kind = 'amount', field = 'cost_to_max' },
        },
    },
}

return T.subject('ZenithMarket', layout)
