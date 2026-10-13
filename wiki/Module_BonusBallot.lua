-- Module:BonusBallot: lays out the tables of Module:BonusBallot/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:BonusBallot|<table>}}. The tables: bonuses.

local T = require('Module:GameTable')

local layout = {}

layout.bonuses = {
    caption = 'Bonuses',
    -- A ballot bonus has no name in the game, and its Type is not one: no card title.
    title = false,
    columns = {
        { kind = 'picture', head = 'Image', id = 'image', field = 'image_file' },
        {
            kind = 'text',
            head = 'Buff',
            id = 'buff',
            field = 'description',
            fill = {
                ['{'] = { kind = 'number', field = 'bonus', format = '%.10g' },
                ['}'] = { kind = 'number', field = 'bonus', format = '%.10g', scale = 0.01, offset = 1 },
                ['#'] = '',
            },
        },
        { kind = 'note', head = 'Type', id = 'type' },
    },
}

return T.subject('BonusBallot', layout)