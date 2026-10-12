-- Module:SkeletonKey: lays out the tables of Module:SkeletonKey/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:SkeletonKey|<table>}}. The tables: prizes.

local T = require('Module:GameTable')

local layout = {}

layout.prizes = {
    caption = 'Skeleton Key Drops',
    form = 'table',
    columns = {
        {
            kind = 'picture', head = 'Prize', id = 'prize', field = 'icon_file', size = 25,
            link = { field = 'link' }, name = 'prize',
        },
        { kind = 'amount', head = 'Amount', id = 'quantity', field = 'quantity' },
        { kind = 'chance', head = 'Chance', id = 'chance', field = 'chance' },
    },
}

return T.subject('SkeletonKey', layout)
