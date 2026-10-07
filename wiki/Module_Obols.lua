-- Module:Obols: lays out the tables of Module:Obols/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Obols|<table>}}. The tables: slots, combining, reroll, fragmenting.

local T = require('Module:GameTable')

local layout = {}

layout.slots = {
    caption = '{tab_caption}',
    form = 'table',
    title = false,
    head = false,
    style = 'text-align:center; min-width:45%;',
    columns = {
        {
            kind = 'spread',
            id = 'slot',
            field = 'slots',
            align = 'center',
            trim = true,
            each = { kind = 'number', field = 'level', bold = true, under = { { kind = 'plain', field = 'shape' } } },
            heads = { value = 'slot_heads' },
        },
    },
}

layout.combining = {
    caption = 'Obol Combining',
    form = 'table',
    columns = {
        { kind = 'plain', head = '', id = 'what', field = 'what' },
        {
            kind = 'spread',
            id = 'tier',
            field = 'values',
            align = 'center',
            each = {
                kind = 'choose',
                by = { field = 'figure' },
                kinds = {
                    chance = { kind = 'chance', zero = '0%' },
                    amount = { kind = 'amount' },
                    coins = { kind = 'coins' },
                },
            },
            heads = { value = 'tier_heads' },
        },
    },
}

layout.reroll = {
    caption = 'Obol Rerolling',
    form = 'table',
    style = 'text-align: center; width:100%;',
    footer = { value = 'footer' },
    columns = {
        { kind = 'plain', head = 'Type', id = 'stat', field = 'stat' },
        {
            kind = 'spread',
            id = 'shape',
            field = 'chances',
            align = 'center',
            each = {
                kind = 'number',
                field = 'chance',
                after = '%',
                format = '%.3g',
                scale = 100,
                ['then'] = {
                    { kind = 'number', field = 'low', before = ': ', after = ' ~ +' },
                    { kind = 'perLevel', field = 'high_curve' },
                    { kind = 'plain', field = 'high_text' },
                },
            },
            heads = { value = 'shape_heads' },
        },
    },
}

layout.fragmenting = {
    caption = 'Obol Fragmenting',
    columns = {
        { kind = 'plain', head = 'Tier', id = 'tier', field = 'name' },
        { kind = 'amount', head = 'Base Fragments', id = 'base', field = 'fragments' },
        {
            kind = 'amount',
            head = 'Fragments w/ Achievement',
            id = 'achievement',
            field = 'fragmentsWithAchievement',
        },
    },
}

return T.subject('Obols', layout)
