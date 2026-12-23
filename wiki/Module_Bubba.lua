-- Module:Bubba: lays out the tables of Module:Bubba/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Bubba|<table>}}. The tables: upgrades, gifts, bonuses, megaflesh.

local T = require('Module:GameTable')

local layout = {}

layout.upgrades = {
    caption = 'Upgrades',
    max_level = 'max_level',
    columns = {
        { kind = 'picture', head = 'colspan="2" | Upgrade', id = 'image', field = 'image_file' },
        { kind = 'plain', field = 'name' },
        {
            kind = 'text',
            head = 'Effect',
            id = 'effect',
            field = 'effect',
            fill = {
                ['{'] = { kind = 'perLevel', field = 'bonus' },
                ['}'] = { kind = 'perLevel', field = 'bonus', before = '(1 + ', after = ')', scale = 0.01 },
                ['$'] = {
                    kind = 'choose',
                    by = { field = 'dollar' },
                    kinds = {
                        discount = {
                            kind = 'perLevel',
                            field = 'bonus',
                            before = '100 × (1 − 1 ÷ (1 + ',
                            after = ' ÷ 100))',
                        },
                        pats = { kind = 'plain', field = 'pats' },
                        happiness = {
                            kind = 'perLevel',
                            field = 'bonus',
                            before = '{min(1, ',
                            after = { field = 'happiness_most' },
                            ['then'] = {
                                { kind = 'perLevel', field = 'bonus', after = { field = 'happiness_half' } },
                                { kind = 'perLevel', field = 'bonus', after = ')}' },
                            },
                        },
                    },
                },
            },
            under = { { kind = 'plain', field = 'capNote', small = true, italic = true } },
            costs = {
                kind = 'costs',
                formula = { field = 'cost_formula' },
                max = { field = 'max_level' },
                note = 'Before discounts.',
            },
        },
    },
}

layout.gifts = {
    caption = 'Gifts',
    columns = {
        { kind = 'picture', head = 'colspan="2" | Gift', id = 'image', field = 'image_file' },
        { kind = 'plain', field = 'name' },
        {
            kind = 'text',
            head = 'Description',
            id = 'description',
            field = 'description',
            fill = {
                ['{'] = { kind = 'number', field = 'bonus' },
                ['}'] = { kind = 'number', field = 'bonus', scale = 0.01, offset = 1 },
            },
        },
    },
}

layout.bonuses = {
    caption = 'Bonuses from Bubba',
    columns = {
        { kind = 'picture', head = 'Image', id = 'image', field = 'image_file' },
        {
            kind = 'text',
            head = 'Bonus per Level',
            id = 'bonus',
            field = 'bonus',
            fill = { ['{'] = { kind = 'number', field = 'bonus_per_level' } },
        },
    },
}

layout.megaflesh = {
    caption = 'Megaflesh',
    columns = {
        {
            kind = 'picture',
            head = 'colspan="2" | Megaflesh',
            id = 'image',
            field = 'image_file',
            link = false,
        },
        { kind = 'name', field = 'name' },
        {
            kind = 'text',
            head = 'Description',
            id = 'description',
            field = 'shown_description',
            fill = { ['$'] = { kind = 'plain', field = 'megaflesh_fill', bold = true } },
        },
    },
}

return T.subject('Bubba', layout)
