-- Module:Tesseract: lays out the tables of Module:Tesseract/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Tesseract|<table>}}. The tables: upgrades.

local T = require('Module:GameTable')

local layout = {}

layout.upgrades = {
    caption = 'All Tesseract upgrades',
    max_level = 'max_level',
    columns = {
        { kind = 'picture', head = 'Image', id = 'image', field = 'image_file' },
        { kind = 'plain', head = 'Name', id = 'name', field = 'name' },
        {
            kind = 'text',
            head = 'Bonus',
            id = 'bonus',
            field = 'text',
            without_totals = true,
            fill = {
                ['{'] = { kind = 'perLevel', field = 'per_level' },
                ['}'] = { kind = 'perLevel', field = 'per_level', before = '(1 + ', after = ')', scale = 0.01 },
                ['$'] = {
                    kind = 'choose',
                    by = { field = 'dollar' },
                    kinds = {
                        amount = { kind = 'amount', field = 'prisma_base', after = { field = 'dollar_after' } },
                        per = {
                            kind = 'perLevel',
                            field = 'per_level',
                            before = { field = 'dollar_before' },
                            after = { field = 'dollar_after' },
                        },
                        hundredths = {
                            kind = 'perLevel',
                            field = 'per_level',
                            before = { field = 'dollar_before' },
                            after = { field = 'dollar_after' },
                            scale = 0.01,
                        },
                    },
                },
            },
        },
        {
            kind = 'costs',
            head = 'Tachyon Type',
            card = 'chips',
            id = 'tachyon',
            formula = { field = 'cost_formula' },
            max = { field = 'max_level' },
            unit = { field = 'cost_unit' },
            note = 'Before discounts.',
            today = {
                kind = 'picture',
                id = 'tachyon_image',
                field = 'tachyon_image_file',
                size = 32,
                name = 'cost_name',
            },
        },
        { kind = 'amount', head = 'Upg To Unlock', id = 'requires', field = 'requires' },
        { kind = 'amount', head = 'Max level', id = 'max', field = 'max_level', empty = '' },
    },
}

return T.subject('Tesseract', layout)
