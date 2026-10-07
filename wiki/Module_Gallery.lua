-- Module:Gallery: lays out the tables of Module:Gallery/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Gallery|<table>}}. The tables: grades, nametags.

local T = require('Module:GameTable')

local layout = {}

layout.grades = {
    caption = 'Showcase Slot Tier',
    form = 'table',
    columns = {
        { kind = 'note', head = 'Slot Type Name', id = 'type', empty = 'n/a' },
        { kind = 'number', head = 'Slot Tier', id = 'tier', field = 'grade', before = 'Tier ', format = '%d' },
        {
            kind = 'number',
            head = 'Trophy Effect',
            id = 'effect',
            field = 'multiplier',
            format = '%g%%',
            scale = 100,
        },
    },
}

layout.nametags = {
    caption = 'Nametags deposited',
    columns = {
        { kind = 'number', head = '# Deposited', id = 'deposited', field = 'deposited', format = '%d' },
        {
            kind = 'number',
            head = 'Bonus Multi',
            id = 'multi',
            field = 'multiplier',
            format = '%g%%',
            scale = 100,
        },
    },
}

return T.subject('Gallery', layout)
