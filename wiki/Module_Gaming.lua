-- Module:Gaming: lays out the tables of Module:Gaming/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Gaming|<table>}}. The tables: superbits, palette, mutations, shellRanks, fertilizer, bogLog, snails, paletteTips, imports, acornShop, kingRat, crownOdds, crownGrid, crownRules.

local T = require('Module:GameTable')

local layout = {}

layout.superbits = {
    caption = 'Superbits',
    board = true,
    id = 'superbits',
    row = 'row',
    column = 'column',
    body = {
        { kind = 'plain', field = 'title', bold = true },
        { kind = 'plain', field = 'text', italic = true },
        { kind = 'bits', field = 'cost' },
    },
}

layout.palette = {
    caption = 'Palette',
    board = true,
    id = 'palette',
    row = 'row',
    column = 'column',
    half = 'half',
    style = 'style',
    body = {
        {
            kind = 'level_group',
            field = 'box',
            least = 0,
            digits = 5,
            body = {
                { kind = 'plain', field = 'name', before = "<br>'''", after = "'''" },
                {
                    kind = 'text',
                    field = 'effect',
                    before = "<br>''",
                    after = "''",
                    bold_fills = true,
                    fill = {
                        ['{'] = { kind = 'perLevel', field = 'curve' },
                        ['#'] = { kind = 'perLevel', field = 'curve' },
                        ['}'] = { kind = 'perLevel', field = 'curve', form = 'multi' },
                    },
                },
                {
                    -- The generated note where the game's text and its code differ.
                    kind = 'plain',
                    field = 'note',
                    before = "<br><small>",
                    after = '</small>',
                },
                { kind = 'plain', field = 'cap_note', before = "<br><small>''", after = "''</small>" },
                {
                    kind = 'chance',
                    field = 'unlock',
                    before = "<br><small>'''Unlock Chance:''' ",
                    after = '<br>',
                    ['then'] = {
                        {
                            kind = 'costs',
                            after = '</small>',
                            formula = { field = 'level_up_formula' },
                            prefix = '1 in ',
                            lines = { { 'Lvl Up Chance', 'next' } },
                            note = 'Before Palette Luck.',
                            today = {
                                kind = 'chance',
                                field = 'level_up',
                                before = "'''Lvl Up Chance:''' ",
                                ['then'] = {
                                    {
                                        kind = 'amount',
                                        field = 'level_up_scale',
                                        before = "<br>'''Lvl Up Chance Scale:''' ",
                                        after = 'x per level',
                                    },
                                },
                            },
                        },
                    },
                },
            },
        },
    },
}

layout.mutations = {
    caption = 'Mutations',
    form = 'table',
    columns = {
        {
            kind = 'picture',
            head = 'Mutation/<br/>Plant Name',
            id = 'name',
            field = 'name_file',
            after = '<br/>',
            ['then'] = { { kind = 'plain', noted = { note = 'plant' } } },
        },
        { kind = 'plain', head = 'Effect', id = 'effect', field = 'text' },
    },
}

layout.shellRanks = {
    caption = 'Total Plants Evolved Requirement For Rank Up',
    form = 'table',
    collapsible = true,
    per_row = 3,
    head = false,
    columns = {
        {
            kind = 'picture',
            id = 'rank',
            field = 'rank_file',
            align = 'center',
            ['then'] = { { kind = 'plain', field = 'label', before = '<br>' } },
        },
        {
            kind = 'plain',
            field = 'need',
            ['then'] = {
                {
                    kind = 'at_level',
                    field = 'box',
                    before = [[

]],
                },
            },
        },
    },
}

layout.fertilizer = {
    caption = 'Fertilizer Upgrades',
    max_level = 'max_level',
    columns = {
        { kind = 'picture', head = 'Image', id = 'picture', field = 'picture_file', role = 'image' },
        { kind = 'plain', head = 'Upgrade', id = 'name', field = 'name' },
        {
            kind = 'plain',
            head = 'Effect',
            id = 'effect',
            field = 'effect_text',
            ['then'] = {
                {
                    kind = 'costs',
                    formula = { field = 'effect_formula' },
                    lines = { { 'At This Level', 'next' } },
                    format = { field = 'effect_format' },
                    unit = { field = 'effect_unit' },
                },
            },
        },
        {
            kind = 'costs',
            head = 'Cost',
            card = 'chips',
            id = 'cost',
            formula = { field = 'cost_formula' },
            max = { field = 'max_level' },
            format = 'bits',
            today = { kind = 'bits', field = 'first_cost', before = "'''Level 0:''' " },
            ['then'] = { { kind = 'plain', field = 'server_note' } },
        },
        { kind = 'note', head = 'Notes', id = 'note' },
    },
}

layout.mutate = {
    caption = 'Mutation Upgrade',
    columns = {
        { kind = 'plain', head = 'Upgrade', id = 'name', field = 'name' },
        {
            kind = 'costs',
            head = 'Chance To Evolve',
            card = 'chips',
            id = 'effect',
            formula = { field = 'effect_formula' },
            lines = { { 'Each Growth Cycle', 'next' } },
            format = { field = 'effect_format' },
            unit = { field = 'effect_unit' },
            today = { kind = 'amount', field = 'first_effect', before = "'''Level 0:''' ", after = { field = 'effect_unit' } },
        },
        {
            kind = 'costs',
            head = 'Cost',
            card = 'chips',
            id = 'cost',
            formula = { field = 'cost_formula' },
            format = 'bits',
            today = { kind = 'bits', field = 'first_cost', before = "'''Level 0:''' " },
        },
        { kind = 'note', head = 'Notes', id = 'note' },
    },
}

layout.bogLog = {
    caption = 'Time Forward For Guesses',
    form = 'table',
    collapsible = true,
    columns = {
        { kind = 'number', head = 'Guess #', id = 'guess', field = 'guess', format = '%d' },
        { kind = 'amount', head = 'Time', id = 'time', field = 'hours', after = { field = 'hours_unit' } },
        { kind = 'chance', head = 'Chance', id = 'chance', field = 'safe' },
        { kind = 'amount', head = 'Bits Multi{{Tooltip|with Pro Log Flipper from Zuperbits|*}}', id = 'multi', field = 'multi', after = 'x' },
    },
}

layout.snails = {
    caption = 'Snail Titles',
    form = 'table',
    collapsible = true,
    columns = {
        { kind = 'number', head = 'Level', id = 'level', field = 'level', format = '%d' },
        { kind = 'plain', head = 'Title', id = 'title', field = 'title' },
        { kind = 'amount', head = 'Bits Multi', id = 'multi', field = 'multi', after = 'x' },
        { kind = 'chance', head = 'Level Up Chance', id = 'success', field = 'success', zero = '&mdash;' },
        { kind = 'chance', head = 'Reset Chance If It Fails', id = 'reset', field = 'reset', zero = '&mdash;' },
    },
}

layout.paletteTips = {
    caption = 'Palette Instructions',
    form = 'table',
    collapsible = true,
    head = false,
    style = 'width:100%',
    columns = { { kind = 'plain', field = 'tip' } },
}

layout.imports = {
    caption = 'Imports',
    columns = {
        { kind = 'picture', head = 'Image', id = 'picture', field = 'picture_file', role = 'image' },
        { kind = 'plain', head = 'Import', id = 'name', field = 'name' },
        {
            kind = 'plain',
            head = 'Effect',
            id = 'effect',
            field = 'flavour',
            italic = true,
            ['then'] = { { kind = 'plain', field = 'effect', before = '<br>' } },
        },
        {
            kind = 'plain',
            head = 'Bonus Per Level',
            id = 'bonus',
            field = 'bonus',
            ['then'] = {
                {
                    kind = 'costs',
                    formula = { field = 'bonus_formula' },
                    lines = { { 'At This Level', 'next' } },
                    format = 'full',
                    unit = { field = 'bonus_unit' },
                },
            },
        },
        {
            kind = 'costs',
            head = 'Cost',
            card = 'chips',
            id = 'cost',
            formula = { field = 'cost_formula' },
            format = 'bits',
            today = { kind = 'bits', field = 'unlock_cost', before = "'''Unlock:''' " },
        },
        { kind = 'note', head = 'Notes', id = 'note' },
    },
}

layout.acornShop = {
    caption = "Acorn Shop",
    columns = {
        { kind = 'plain', head = 'Upgrade', id = 'name', field = 'name' },
        {
            kind = 'plain',
            head = 'Bonus',
            id = 'bonus',
            field = 'bonus',
            ['then'] = {
                {
                    kind = 'costs',
                    formula = { field = 'bonus_formula' },
                    lines = { { 'At This Level', 'next' } },
                    format = 'full',
                    unit = { field = 'bonus_unit' },
                },
            },
        },
        {
            kind = 'costs',
            head = 'Cost',
            card = 'chips',
            id = 'cost',
            formula = { field = 'cost_formula' },
            format = 'full',
            unit = { field = 'unit' },
        },
        { kind = 'note', head = 'Notes', id = 'note' },
    },
}

layout.kingRat = {
    caption = "King Rat's Upgrades",
    columns = {
        { kind = 'plain', head = 'Upgrade', id = 'name', field = 'name' },
        {
            kind = 'plain',
            head = 'Bonus',
            id = 'bonus',
            field = 'bonus',
            ['then'] = {
                {
                    kind = 'costs',
                    formula = { field = 'bonus_formula' },
                    lines = { { 'At This Level', 'next' } },
                    format = 'full',
                    unit = { field = 'bonus_unit' },
                },
            },
        },
        {
            kind = 'costs',
            head = 'Cost',
            card = 'chips',
            id = 'cost',
            formula = { field = 'cost_formula' },
            format = 'full',
            unit = { field = 'unit' },
        },
        { kind = 'note', head = 'Notes', id = 'note' },
    },
}

layout.crownOdds = {
    caption = 'Crown Chance By Evolution',
    form = 'table',
    -- The chance multiplier the reader has (100 is none), read by every row's line.
    page_input = { name = 'crownmulti', label = 'Your Crown Chance Multiplier (%)', least = 100 },
    columns = {
        { kind = 'number', head = 'Royale Evolution', id = 'evolution', field = 'stage', format = '%d' },
        {
            kind = 'chance',
            head = 'Base Chance',
            id = 'chance',
            field = 'chance',
            ['then'] = {
                {
                    kind = 'costs',
                    formula = { field = 'with_formula' },
                    -- The row's box is the crowns already reclaimed.
                    lines = { { "Next Crown, the King Rat Screen's Estimate", 'next' } },
                    format = 'full',
                    unit = '%',
                },
            },
        },
    },
}

layout.crownGrid = {
    caption = 'Where A Found Crown Lands',
    form = 'table',
    collapsible = true,
    columns = {
        { kind = 'picture', head = 'Plant', id = 'plant', field = 'plant_file', role = 'image' },
        { kind = 'chance', head = 'Evo 1', id = 'e0', field = 'e0', zero = '&mdash;' },
        { kind = 'chance', head = 'Evo 2', id = 'e1', field = 'e1', zero = '&mdash;' },
        { kind = 'chance', head = 'Evo 3', id = 'e2', field = 'e2', zero = '&mdash;' },
        { kind = 'chance', head = 'Evo 4', id = 'e3', field = 'e3', zero = '&mdash;' },
        { kind = 'chance', head = 'Evo 5', id = 'e4', field = 'e4', zero = '&mdash;' },
        { kind = 'chance', head = 'Evo 6', id = 'e5', field = 'e5', zero = '&mdash;' },
        { kind = 'chance', head = 'Evo 7', id = 'e6', field = 'e6', zero = '&mdash;' },
        { kind = 'chance', head = 'Evo 8', id = 'e7', field = 'e7', zero = '&mdash;' },
        { kind = 'chance', head = 'Evo 9', id = 'e8', field = 'e8', zero = '&mdash;' },
        { kind = 'chance', head = 'Evo 10', id = 'e9', field = 'e9', zero = '&mdash;' },
    },
}

layout.crownRules = {
    caption = 'How A Crown Is Found',
    form = 'table',
    head = false,
    style = 'width:100%',
    columns = { { kind = 'plain', field = 'text' } },
}

return T.subject('Gaming', layout)