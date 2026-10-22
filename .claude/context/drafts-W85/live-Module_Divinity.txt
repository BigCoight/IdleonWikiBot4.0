-- Module:Divinity: lays out the tables of Module:Divinity/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Divinity|<table>}}. The tables: styles, offerings, links, blessings, divines (each god's links and blessing in one card).

local T = require('Module:GameTable')

local layout = {}

layout.styles = {
    caption = 'Styles',
    columns = {
        { kind = 'picture', head = 'Style', id = 'style', field = 'style_file', size = 57 },
        { kind = 'amount', head = 'Level Requirement', id = 'level', field = 'level_required' },
        { kind = 'text', head = 'Description', id = 'text', field = 'description' },
    },
}

layout.offerings = {
    caption = 'Sacrifice Costs',
    collapsible = true,
    columns = {
        { kind = 'number', head = 'Divines Pleased Before', id = 'pleased', field = 'divines_pleased' },
        {
            kind = 'spread',
            id = 'c',
            field = 'costs',
            each = { kind = 'amount' },
            heads = { value = 'c_heads' },
        },
    },
}

layout.links = {
    wide = true,
    columns = {
        { kind = 'picture', head = 'Name', id = 'name', field = 'name_file', link = { field = 'name' } },
        { kind = 'text', head = 'Major Link Bonus', id = 'major', field = 'granted_major' },
        {
            kind = 'text',
            head = 'Minor Link Bonus (by Divinity Level)',
            id = 'minor',
            field = 'granted_passive',
            fill = { ['{'] = { kind = 'perLevel', field = 'passive_curve' } },
            under = { { kind = 'amount', field = 'granted_passive_max', before = 'Approaches ', small = true } },
        },
    },
}

layout.blessings = {
    max_level = 'blessing_max_level',
    wide = true,
    columns = {
        { kind = 'picture', head = 'Name', id = 'name', field = 'name_file', link = { field = 'name' } },
        {
            kind = 'text',
            head = 'Blessing (by Blessing Level)',
            id = 'blessing',
            field = 'blessing_bonus',
            fill = { ['{'] = { kind = 'perLevel', field = 'blessing_curve' } },
            under = { { kind = 'plain', field = 'blessing_note', small = true, italic = true } },
        },
        {
            kind = 'costs',
            head = 'Blessing Cost',
            id = 'cost',
            formula = { field = 'cost_formula' },
            max = { field = 'blessing_max_level' },
            format = { field = 'cost_format' },
            unit = { field = 'cost_unit' },
            today = {
                kind = 'price',
                field = 'total_cost',
                before = "'''Total:''' ",
                currency = { field = 'blessing_currency' },
            },
        },
    },
}

-- Each god once: its banner, then its link bonuses, then its blessing.
layout.divines = {
    caption = 'The Divines',
    max_level = 'blessing_max_level',
    wide = true,
    columns = {
        { kind = 'picture', head = 'Name', id = 'name', field = 'name_file' },
        { kind = 'text', head = 'Major Link Bonus', id = 'major', field = 'granted_major' },
        {
            kind = 'text',
            head = 'Minor Link Bonus (by Divinity Level)',
            id = 'minor',
            field = 'granted_passive',
            fill = { ['{'] = { kind = 'perLevel', field = 'passive_curve' } },
            under = { { kind = 'amount', field = 'granted_passive_max', before = 'Approaches ', small = true } },
        },
        {
            kind = 'text',
            head = 'Blessing (by Blessing Level)',
            id = 'blessing',
            field = 'blessing_bonus',
            fill = { ['{'] = { kind = 'perLevel', field = 'blessing_curve' } },
            under = { { kind = 'plain', field = 'blessing_note', small = true, italic = true } },
        },
        {
            kind = 'costs',
            head = 'Blessing Cost',
            id = 'cost',
            formula = { field = 'cost_formula' },
            max = { field = 'blessing_max_level' },
            format = { field = 'cost_format' },
            unit = { field = 'cost_unit' },
            today = {
                kind = 'price',
                field = 'total_cost',
                before = "'''Total:''' ",
                currency = { field = 'blessing_currency' },
            },
        },
    },
}

return T.subject('Divinity', layout)