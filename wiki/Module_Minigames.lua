-- Module:Minigames: lays out the tables of Module:Minigames/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Minigames|<table>}}. The tables: hoops, darts, rings, wind.

local T = require('Module:GameTable')

local layout = {}

layout.hoops = {
    columns = {
        { kind = 'plain', head = 'Bonus', id = 'name', field = 'number', before = 'Upgrade ' },
        {
            kind = 'text',
            head = 'Effect',
            id = 'effect',
            field = 'text',
            fill = {
                ['{'] = { kind = 'perLevel', field = 'per_level' },
                ['}'] = { kind = 'perLevel', field = 'per_level', form = 'multi' },
            },
            costs = { kind = 'costs', formula = { field = 'cost_formula' }, unit = ' points' },
        },
    },
}

layout.darts = {
    columns = {
        { kind = 'plain', head = 'Bonus', id = 'name', field = 'number', before = 'Upgrade ' },
        {
            kind = 'text',
            head = 'Effect',
            id = 'effect',
            field = 'text',
            fill = {
                ['{'] = { kind = 'perLevel', field = 'per_level' },
                ['}'] = { kind = 'perLevel', field = 'per_level', form = 'multi' },
            },
            costs = { kind = 'costs', formula = { field = 'cost_formula' }, unit = ' points' },
        },
    },
}

layout.rings = {
    caption = 'Darts Rings',
    form = 'table',
    footer_form = 'lines',
    footer = { value = 'footer' },
    columns = {
        { kind = 'plain', head = 'Ring', id = 'name', field = 'ring_name' },
        { kind = 'amount', head = 'Points', id = 'points', field = 'points', before = '+' },
        { kind = 'plain', head = 'Stops Scoring', id = 'stops', field = 'stops' },
    },
}

layout.wind = {
    caption = 'Darts Wind',
    form = 'table',
    intro = { value = 'intro' },
    columns = {
        { kind = 'amount', head = 'Scoring Hits', id = 'hits', field = 'hits' },
        {
            kind = 'amount',
            head = 'Wind Speed',
            id = 'speed',
            field = 'low',
            ['then'] = { { kind = 'amount', field = 'high', before = ' to ', after = ' mph' } },
        },
        {
            kind = 'amount',
            head = 'Direction',
            id = 'direction',
            field = 'from_off',
            after = { field = 'from_way' },
            empty = 'straight',
            ['then'] = {
                {
                    kind = 'choose',
                    before = ' to ',
                    by = { field = 'to_kind' },
                    kinds = {
                        angle = { kind = 'amount', field = 'to_off', after = { field = 'to_way' } },
                        straight = { kind = 'plain', field = 'to_kind' },
                    },
                },
            },
        },
    },
}

return T.subject('Minigames', layout)
