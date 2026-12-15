-- Module:AtomCollider: lays out the tables of Module:AtomCollider/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:AtomCollider|<table>}}. The tables: atoms.

local T = require('Module:GameTable')

local layout = {}

-- The headings of cost were computed from the data: read them from T.values.
layout.atoms = {
    caption = 'Atoms',
    max_level = 'max_level',
    classes = 'Building',
    group = { field = 'opened', title = '{opens_heading}', heads = {}, style = 'text-align:center' },
    columns = {
        {
            kind = 'picture',
            head = 'Atom Image',
            id = 'image',
            field = 'image_file',
            noted = { note = 'file' },
        },
        { kind = 'plain', head = 'Name', id = 'name', field = 'name' },
        {
            kind = 'text',
            head = 'Effect',
            id = 'effect',
            field = 'text',
            fill = {
                ['{'] = { kind = 'perLevel', field = 'per_level' },
                ['~'] = { kind = 'perLevel', field = 'one_per_level' },
            },
            under = { { kind = 'plain', noted = { note = 'after' } } },
        },
        {
            kind = 'costs',
            head = { value = 'cost_head' },
            card = 'chips',
            id = 'cost',
            formula = { field = 'cost_formula' },
            max = { field = 'max_level' },
            unit = 'x Atoms',
            note = 'Before reductions.',
            today = { kind = 'amount', field = 'first_cost', before = 'Level 1: {{Icons|Atoms}} ' },
        },
    },
}

return T.subject('AtomCollider', layout)
