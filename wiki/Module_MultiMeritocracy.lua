-- Module:MultiMeritocracy: lays out the tables of Module:MultiMeritocracy/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:MultiMeritocracy|<table>}}. The tables: bonuses.

local T = require('Module:GameTable')

local layout = {}

layout.bonuses = {
    caption = 'Bonuses',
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
    },
}

return T.subject('MultiMeritocracy', layout)
