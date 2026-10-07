-- Module:SetBonuses: lays out the tables of Module:SetBonuses/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:SetBonuses|<table>}}. The tables: sets.

local T = require('Module:GameTable')

local layout = {}

layout.sets = {
    caption = 'The Sets',
    columns = {
        { kind = 'plain', head = 'Name', id = 'name', field = 'name' },
        {
            kind = 'text',
            head = 'Bonus',
            id = 'bonus',
            field = 'text',
            role = 'long',
            fill = {
                ['{'] = { kind = 'number', field = 'bonus', format = '%.10g' },
                ['}'] = { kind = 'number', field = 'bonus', format = '%.10g', scale = 0.01, offset = 1 },
                ['#'] = '',
            },
        },
        {
            kind = 'list',
            head = 'Requirements',
            id = 'requirements',
            field = 'needs',
            role = 'long',
            each = {
                kind = 'choose',
                by = { field = 'kind' },
                kinds = {
                    item = { kind = 'item', field = 'name' },
                    some = {
                        kind = 'plain',
                        field = 'head',
                        after = ' of: ',
                        ['then'] = {
                            {
                                kind = 'list',
                                field = 'choices',
                                before = '<small>',
                                after = '</small>',
                                each = { kind = 'link', field = 'name' },
                                sep = ', ',
                            },
                        },
                    },
                },
            },
            sep = ' , ',
        },
    },
}

return T.subject('SetBonuses', layout)
