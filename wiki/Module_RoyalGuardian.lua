-- Module:RoyalGuardian: lays out the tables of Module:RoyalGuardian/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:RoyalGuardian|<table>}}. The tables: statues, orblets, flairs, outposts.

local T = require('Module:GameTable')

local layout = {}

layout.statues = {
    caption = 'Royal Statues',
    -- The bonus and the enchant's chance start at level 1: a restore takes the statue there.
    min_level = 1,
    columns = {
        { kind = 'plain', head = 'Statue', id = 'name', field = 'shown_name' },
        {
            kind = 'text',
            head = 'Bonus',
            id = 'bonus',
            field = 'text',
            screen = 'Royal Statues',
            fill = { ['}'] = { kind = 'perLevel', field = 'curve' } },
        },
        {
            kind = 'item',
            head = 'Restore Item',
            id = 'restore',
            field = 'restore_item',
            quantity = { kind = 'amount', field = 'per_try' },
        },
        { kind = 'chance', head = 'Restore Chance', id = 'restoreChance', field = 'restore_chance' },
        {
            kind = 'item',
            head = 'Enchant Item',
            id = 'enchant',
            field = 'enchant_item',
            quantity = { kind = 'amount', field = 'per_try' },
        },
        {
            -- The chance of the next enchant at the level typed, as tries.
            kind = 'costs',
            head = 'Enchant Chance',
            id = 'enchantChance',
            chip = 'big',
            formula = { field = 'enchant_tries' },
            prefix = '1 in ',
            lines = { { 'At this level', 'next' } },
            today = {
                kind = 'chance',
                field = 'enchant_chance',
                ['then'] = {
                    {
                        kind = 'plain',
                        field = 'enchant_line',
                        before = ' at level 1<br><small>At level L: ',
                        after = '</small>',
                    },
                },
            },
        },
    },
}

layout.orblets = {
    caption = 'Orblet Shop',
    max_level = 'level_box',
    columns = {
        { kind = 'name', head = 'Upgrade', id = 'name', field = 'name' },
        {
            kind = 'choose',
            head = 'Bonus',
            id = 'bonus',
            by = { field = 'kind' },
            kinds = {
                upgrade = {
                    kind = 'text',
                    field = 'text',
                    fill = {
                        ['{'] = { kind = 'perLevel', field = 'per_level' },
                        ['}'] = { kind = 'perLevel', field = 'per_level', form = 'multi' },
                    },
                },
                glory = {
                    kind = 'plain',
                    field = 'offer',
                    under = {
                        { kind = 'plain', field = 'glorified', before = 'Once glorified: ' },
                        { kind = 'plain', field = 'no_outpost', before = 'On a map with no outpost: ' },
                    },
                },
            },
        },
        { kind = 'amount', head = 'Max Lv', id = 'max', field = 'max_level', empty = '&mdash;' },
        {
            kind = 'choose',
            head = 'Cost',
            card = 'chips',
            id = 'cost',
            by = { field = 'kind' },
            kinds = {
                upgrade = {
                    kind = 'costs',
                    formula = { field = 'cost_formula' },
                    max = { field = 'max_level' },
                    unit = ' Orblets',
                    today = { kind = 'amount', field = 'cost_to_max', empty = '&mdash;' },
                },
                glory = {
                    kind = 'number',
                    field = 'price',
                    after = '&times; {{ItemDisplay|Orblet}} each purchase',
                    commas = true,
                    under = { { kind = 'plain', field = 'price_note', small = true } },
                },
            },
        },
    },
}

layout.flairs = {
    caption = 'Statue Flairs',
    form = 'table',
    sortable = true,
    intro = { value = 'intro' },
    columns = {
        { kind = 'item', head = 'Statue', id = 'statue', field = 'statue' },
        { kind = 'item', head = 'Marble', id = 'marble', field = 'marble' },
        {
            kind = 'spread',
            id = 'tier',
            field = 'costs',
            each = { kind = 'number', field = 'cost', commas = true },
            heads = { value = 'tier_heads' },
        },
    },
}

layout.outposts = {
    caption = 'Outposts',
    form = 'table',
    collapsible = true,
    sortable = true,
    columns = {
        { kind = 'plain', head = 'World', id = 'world', field = 'world', empty = '&mdash;' },
        { kind = 'area', head = 'Map', id = 'map', field = 'map' },
        { kind = 'amount', head = 'Kills to Clear', id = 'kills', field = 'kills' },
    },
}

return T.subject('RoyalGuardian', layout)
