-- Module:LimitedSpecials: lays out the tables of Module:LimitedSpecials/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:LimitedSpecials|<table>}}. The tables: periods.

local T = require('Module:GameTable')

local layout = {}

layout.periods = {
    caption = 'Limited Specials',
    max_level = 'max',
    title = 'name',
    style = 'text-align:center',
    sections = {
        field = 'period',
        level = 2,
        sep = [[


]],
        heading = '{heading}',
        intro = '[[File:{banner}|center]]',
    },
    columns = {
        {
            kind = 'picture',
            head = 'Image',
            id = 'image',
            field = 'image_file',
            size = 50,
            link = { field = 'item' },
        },
        { kind = 'plain', head = 'Name', id = 'name', field = 'name_shown' },
        { kind = 'plain', head = 'Description', id = 'description', field = 'description' },
        {
            kind = 'number',
            head = 'Max Purchases',
            id = 'max',
            field = 'max',
            empty = '&infin;',
            commas = true,
        },
        {
            kind = 'costs',
            head = 'Gem Costs',
            id = 'costs',
            formula = { field = 'cost_formula' },
            max = { field = 'max' },
            format = 'full',
            unit = ' gems',
            today = { kind = 'plain', field = 'today' },
        },
    },
}

return T.subject('LimitedSpecials', layout)
