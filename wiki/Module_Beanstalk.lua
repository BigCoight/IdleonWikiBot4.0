-- Module:Beanstalk: lays out the tables of Module:Beanstalk/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Beanstalk|<table>}}. The tables: foods, bonuses.

local T = require('Module:GameTable')

local layout = {}

layout.foods = {
    caption = 'Foods the Beanstalk Takes',
    sortable = true,
    columns = {
        { kind = 'number', head = '#', id = 'place', field = 'position', align = 'center' },
        { kind = 'item', head = 'Food', id = 'food', field = 'food' },
        {
            kind = 'text',
            head = 'Effect',
            id = 'effect',
            field = 'effect',
            marks = '[',
            fill = {
                ['['] = {
                    kind = 'list',
                    field = 'bonus_range',
                    each = { kind = 'amount' },
                    sep = { field = 'range_join' },
                },
            },
        },
    },
}

layout.bonuses = {
    caption = 'Base Bonus by Stack',
    sortable = true,
    columns = {
        { kind = 'item', head = 'Food', id = 'food', field = 'food' },
        {
            kind = 'spread',
            id = 'tier',
            field = 'bonuses',
            align = 'center',
            each = { kind = 'amount', before = '+', after = { field = 'unit' } },
            heads = { value = 'tier_heads' },
        },
    },
}

return T.subject('Beanstalk', layout)
