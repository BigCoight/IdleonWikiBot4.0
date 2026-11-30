-- Module:Minehead: lays out the tables of Module:Minehead/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Minehead|<table>}}. The tables: upgrades, opponents.

local T = require('Module:GameTable')

local layout = {}

layout.upgrades = {
    caption = 'Upgrades',
    max_level = 'max_level',
    columns = {
        { kind = 'picture', head = 'colspan="2" | Name', id = 'image', field = 'image_file' },
        { kind = 'plain', field = 'name' },
        { kind = 'amount', head = 'Max Level', id = 'max', field = 'max_level' },
        {
            kind = 'text',
            head = 'Description',
            id = 'effect',
            field = 'text',
            fill = {
                ['{'] = { kind = 'perLevel', field = 'curve' },
                ['}'] = { kind = 'perLevel', field = 'curve', form = 'multi' },
                ['$'] = {
                    kind = 'choose',
                    by = { field = 'dollar' },
                    kinds = {
                        curve = { kind = 'perLevel', field = 'dollar_curve', after = { field = 'dollar_unit' } },
                        words = { kind = 'plain', field = 'dollar_words' },
                    },
                },
            },
            under = {
                { kind = 'plain', field = 'dollar_note', small = true, italic = true },
                { kind = 'plain', field = 'capNote', small = true, italic = true },
                { kind = 'list', field = 'capLines', each = { kind = 'plain' }, small = true, italic = true },
            },
            costs = {
                kind = 'costs',
                today = { kind = 'amount', field = 'first_cost', before = "<br>'''Level 1 cost:''' " },
                formula = { field = 'cost_formula' },
                max = { field = 'cost_max' },
                note = { field = 'cost_note' },
            },
        },
        { kind = 'amount', head = 'Research Level Required', id = 'research', field = 'research' },
    },
}

layout.opponents = {
    caption = 'Opponents & Bonuses',
    footer_form = 'small',
    footer = { value = 'footer' },
    columns = {
        { kind = 'picture', head = 'Minehead', id = 'picture', field = 'picture_file', size = 80 },
        {
            kind = 'text',
            head = 'Bonus',
            id = 'bonus',
            field = 'bonus',
            role = 'long',
            fill = {
                ['{'] = { kind = 'number', field = 'amount' },
                ['}'] = { kind = 'number', field = 'amount', format = '%.2f', scale = 0.01, offset = 1 },
            },
        },
        { kind = 'plain', head = 'Introduction', id = 'intro', field = 'intro', role = 'long' },
        { kind = 'amount', head = 'Hp', id = 'hp', field = 'hit_points' },
        { kind = 'amount', head = 'Depth Charges', id = 'charges', field = 'depth_charges' },
    },
}

return T.subject('Minehead', layout)