-- Module:LegendTalents: lays out the tables of Module:LegendTalents/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:LegendTalents|<table>}}. The tables: talents.

local T = require('Module:GameTable')

local layout = {}

layout.talents = {
    caption = 'Legend Talents',
    columns = {
        { kind = 'picture', head = 'Image', id = 'image', field = 'image_file' },
        { kind = 'plain', head = 'Name', id = 'name', field = 'name' },
        {
            kind = 'text',
            head = 'Description',
            id = 'description',
            field = 'text',
            autolink = true,
            fill = {
                ['{'] = { kind = 'perLevel', field = 'curve' },
                ['}'] = { kind = 'perLevel', field = 'curve', form = 'multi' },
                ['$'] = { kind = 'perLevel', field = 'dollar_curve' },
            },
            under = {
                { kind = 'plain', field = 'dollar_note', small = true, italic = true },
                { kind = 'plain', field = 'skills_note', small = true, italic = true },
                -- Every source of the extra levels, each linked to where it is explained.
                {
                    kind = 'list',
                    field = 'raised_by',
                    before = 'Max Level increased by ',
                    sep = ' and ',
                    each = { kind = 'link', field = 'name', to = { field = 'link' } },
                },
                {
                    kind = 'link',
                    field = 'unlocked_by',
                    before = 'Unlocked by the Luminous Menagerie: ',
                    to = { field = 'unlocked_link' },
                },
            },
        },
        {
            kind = 'amount',
            head = 'Max Level',
            id = 'max',
            field = 'max_level',
            ['then'] = {
                {
                    kind = 'tooltip',
                    field = 'raised_extra',
                    before = ' ',
                    hover = { field = 'raised_hover' },
                    to = { field = 'raised_link' },
                },
            },
        },
    },
}

return T.subject('LegendTalents', layout)