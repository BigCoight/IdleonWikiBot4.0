-- Module:JellySlots: lays out the tables of Module:JellySlots/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:JellySlots|<table>}}. The tables: free, plots.

local T = require('Module:GameTable')

local layout = {}

layout.free = {
    caption = 'Slots opened for free',
    columns = {
        { kind = 'plain', head = 'Source', id = 'source', field = 'source' },
        { kind = 'amount', head = 'Obstruction', id = 'number', field = 'number' },
        {
            kind = 'list',
            head = 'Slots',
            id = 'slots',
            field = 'slots',
            each = { kind = 'plain' },
            sep = ', ',
        },
    },
}

layout.plots = {
    caption = 'Plots',
    form = 'table',
    columns = {
        { kind = 'amount', head = 'Plot', id = 'number', field = 'number' },
        { kind = 'amount', head = 'Across', id = 'across', field = 'across' },
        { kind = 'amount', head = 'Down', id = 'down', field = 'down' },
        { kind = 'amount', head = 'First slot', id = 'first_slot', field = 'first_slot' },
    },
}

return T.subject('JellySlots', layout)
