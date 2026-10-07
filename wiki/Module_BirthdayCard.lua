-- Module:BirthdayCard: lays out the tables of Module:BirthdayCard/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:BirthdayCard|<table>}}. The tables: drops.

local T = require('Module:GameTable')

local layout = {}

layout.drops = {
    caption = 'Birthday Card Drops',
    form = 'table',
    columns = {
        {
            kind = 'choose',
            head = 'Drop',
            id = 'item',
            by = { field = 'drop_kind' },
            kinds = {
                recipe = { kind = 'item', field = 'item', after = ' recipe' },
                item = { kind = 'item', field = 'item', quantity = { kind = 'amount', field = 'quantity' } },
            },
        },
        { kind = 'chance', head = 'Chance', id = 'chance', field = 'chance' },
    },
}

return T.subject('BirthdayCard', layout)
