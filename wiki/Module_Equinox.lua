-- Module:Equinox: lays out the tables of Module:Equinox/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Equinox|<table>}}. The tables: upgrades, dreams, nightmares, bar.

local T = require('Module:GameTable')

local layout = {}

layout.upgrades = {
    caption = 'Dream Upgrades',
    style = 'text-align:center',
    columns = {
        {
            kind = 'picture',
            head = 'Upgrade',
            id = 'upgrade',
            field = 'upgrade_file',
            name = 'name',
            sep = '<br>',
        },
        {
            kind = 'text',
            head = 'Description',
            id = 'description',
            field = 'upgrade',
            without_totals = true,
            fill = { ['{'] = '+', ['}'] = { kind = 'perLevel', field = 'added_per_level' } },
        },
        {
            kind = 'number',
            head = 'Max Level',
            card = 'chips',
            id = 'max',
            field = 'max_level',
            format = '%.0f',
            under = {
                {
                    kind = 'list',
                    field = 'max_clouds',
                    each = {
                        kind = 'number',
                        field = 'max',
                        format = '%.0f',
                        ['then'] = { { kind = 'number', field = 'cloud', format = '%.0f', before = ' with Dream Cloud #' } },
                    },
                },
                {
                    kind = 'number',
                    field = 'max_super_bit_levels',
                    format = '%.0f',
                    before = '+',
                    ['then'] = { { kind = 'plain', field = 'max_super_bit', before = ' with the Duperbit ' } },
                },
                { kind = 'text', field = 'max_win_bonus', fill = { ['{'] = 'x' }, after = ' (Summoning winner bonus)' },
            },
        },
        { kind = 'note', head = 'Unlocks', id = 'unlocks' },
    },
}

layout.dreams = {
    caption = 'Dream Clouds',
    columns = {
        { kind = 'number', head = '№', id = 'number', field = 'number' },
        { kind = 'text', head = 'Dream', id = 'dream', field = 'challenge' },
        {
            kind = 'text', head = 'Upgrade/Unlock', id = 'reward', field = 'reward',
            -- The talent a dream's cloud opens, where it opens one.
            ['then'] = { { kind = 'plain', field = 'talent', before = ': ' } },
        },
    },
}

layout.nightmares = {
    caption = 'Equinox Nightmares',
    columns = {
        { kind = 'number', head = '№', id = 'number', field = 'number' },
        { kind = 'text', head = 'Nightmare', id = 'nightmare', field = 'challenge' },
        { kind = 'text', head = 'Upgrade/Unlock', id = 'reward', field = 'reward' },
    },
}

layout.bar = {
    columns = {
        { kind = 'number', head = 'Upgrade Number', id = 'upgrade', field = 'upgrade_levels' },
        { kind = 'amount', head = 'Requirement', id = 'fill', field = 'fill_required' },
    },
}

return T.subject('Equinox', layout)