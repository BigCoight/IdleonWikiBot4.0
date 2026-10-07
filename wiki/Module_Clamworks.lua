-- Module:Clamworks: lays out the tables of Module:Clamworks/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Clamworks|<table>}}. The tables: promotions, upgrades.

local T = require('Module:GameTable')

local layout = {}

layout.promotions = {
    caption = 'Bonuses from the Clamworks',
    columns = {
        { kind = 'plain', head = 'Level', id = 'level', field = 'level' },
        {
            kind = 'text',
            head = 'Effect',
            id = 'effect',
            field = 'text',
            fill = { ['}'] = { kind = 'plain', field = 'class_exp' } },
        },
    },
}

layout.upgrades = {
    caption = 'Upgrades',
    page_input = { name = 'promotion', label = 'Promotion', least = 0 },
    columns = {
        { kind = 'name', head = 'Upgrade', id = 'name', field = 'name' },
        {
            kind = 'text',
            head = 'Effect',
            id = 'effect',
            field = 'text',
            fill = {
                ['}'] = {
                    kind = 'choose',
                    by = { field = 'multi_kind' },
                    kinds = {
                        curve = { kind = 'perLevel', field = 'per_level', bold = true, form = 'multi' },
                        text = { kind = 'plain', field = 'multi_text', bold = true },
                    },
                },
                ['$'] = {
                    kind = 'choose',
                    by = { field = 'dollar_kind' },
                    kinds = {
                        curve = { kind = 'perLevel', field = 'dollar_curve', bold = true },
                        text = { kind = 'plain', field = 'dollar_text', bold = true },
                    },
                },
            },
            costs = {
                kind = 'costs',
                formula = { field = 'cost_formula' },
                note = 'At the promotion above; before discounts.',
            },
        },
    },
}

return T.subject('Clamworks', layout)
