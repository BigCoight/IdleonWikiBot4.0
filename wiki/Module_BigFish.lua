-- Module:BigFish: lays out the tables of Module:BigFish/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:BigFish|<table>}}. The tables: advice.

local T = require('Module:GameTable')

local layout = {}

layout.advice = {
    caption = 'Advice 4 $',
    columns = {
        { kind = 'plain', head = 'Name', id = 'name', field = 'name' },
        {
            kind = 'text',
            head = 'Info',
            id = 'info',
            field = 'text',
            fill = {
                ['{'] = {
                    kind = 'choose',
                    by = { field = 'fill' },
                    kinds = {
                        curve = { kind = 'perLevel', field = 'curve', bold = true },
                        text = { kind = 'plain', field = 'bonus_text', bold = true },
                    },
                },
                ['}'] = {
                    kind = 'choose',
                    by = { field = 'fill' },
                    kinds = {
                        curve = { kind = 'perLevel', field = 'curve', bold = true, form = 'multi' },
                        text = { kind = 'plain', field = 'multi_text', bold = true },
                    },
                },
            },
        },
    },
}

return T.subject('BigFish', layout)
