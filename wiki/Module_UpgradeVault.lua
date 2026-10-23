-- Module:UpgradeVault: lays out the tables of Module:UpgradeVault/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:UpgradeVault|<table>}}. The tables: upgrades, glimbo.

local T = require('Module:GameTable')

local layout = {}

layout.upgrades = {
    caption = 'Upgrade Vault Bonuses',
    max_level = 'max_level',
    highlight = {
        field = 'mastery',
        styles = {
            ['32'] = " style='background-color: rgba(76, 222, 255, 0.25)'",
            ['61'] = " style='background-color: rgba(120, 222, 115, 0.25)'",
            ['89'] = " style='background-color: rgba(222, 125, 115, 0.25)'",
        },
    },
    columns = {
        {
            kind = 'picture',
            head = 'Upgrade',
            id = 'upgrade',
            field = 'upgrade_file',
            name = 'shown',
            sep = '<br><h6>',
        },
        {
            kind = 'text',
            head = 'Bonus',
            id = 'bonus',
            field = 'text',
            fill = {
                ['{'] = { kind = 'perLevel', field = 'per_level' },
                ['^'] = { kind = 'perLevel', field = 'per_level' },
                ['}'] = { kind = 'perLevel', field = 'per_level', before = '(1 + ', after = ')', scale = 0.01 },
                ['$'] = {
                    kind = 'perLevel',
                    field = 'per_level',
                    before = '100 × (1 − 1 ÷ (1 + ',
                    after = ' ÷ 100))',
                },
            },
            ['then'] = {
                {
                    kind = 'text',
                    field = 'second',
                    before = ' ',
                    fill = {
                        ['{'] = { kind = 'perLevel', field = 'per_level' },
                        ['^'] = { kind = 'perLevel', field = 'per_level' },
                        ['}'] = {
                            kind = 'perLevel',
                            field = 'per_level',
                            before = '(1 + ',
                            after = ')',
                            scale = 0.01,
                        },
                        ['$'] = {
                            kind = 'perLevel',
                            field = 'per_level',
                            before = '100 × (1 − 1 ÷ (1 + ',
                            after = ' ÷ 100))',
                        },
                    },
                },
            },
            under = {
                { kind = 'plain', field = 'extras', small = true },
                { kind = 'amount', field = 'max_level', before = "'''Max Level:''' ", empty = "'''Max Level:''' no cap" },
                {
                    kind = 'list',
                    field = 'raised_by',
                    sep = ' · ',
                    before = "'''Max Level raised by:''' ",
                    each = {
                        kind = 'link',
                        field = 'name',
                        to = { field = 'page' },
                        ['then'] = {
                            { kind = 'amount', field = 'adds', before = ' +' },
                            { kind = 'plain', field = 'per', before = ' a ' },
                            {
                                kind = 'list',
                                field = 'with',
                                sep = ' and ',
                                before = ' (more with ',
                                after = ')',
                                each = { kind = 'link', field = 'name', to = { field = 'page' } },
                            },
                        },
                    },
                },
            },
        },
        {
            kind = 'costs',
            head = 'Cost',
            id = 'cost',
            formula = { field = 'cost_formula' },
            max = { field = 'max_level' },
            format = 'coins',
            note = 'Before discounts.',
            today = {
                kind = 'coins',
                field = 'base_cost',
                before = "'''Base Cost:''' ",
                format = '%.10g',
                ['then'] = {
                    {
                        kind = 'number',
                        field = 'cost_scaling',
                        before = "<br>'''Increment:''' ",
                        after = 'x',
                        format = '%.10g',
                    },
                    {
                        kind = 'coins',
                        field = 'total_cost',
                        before = "<br>'''Total Cost:''' ",
                        format = '%.0f',
                    },
                },
            },
        },
        {
            kind = 'amount',
            head = 'Upgrades Required',
            id = 'requires',
            field = 'requires',
            empty = 'Initially',
        },
        {
            kind = 'list',
            head = 'Hint',
            id = 'hints',
            field = 'hints',
            each = { kind = 'text' },
        },
        { kind = 'note', head = 'Notes', id = 'note' },
    },
}

layout.glimbo = {
    caption = "Glimbo's Swap Meet",
    placeholder = 'Trades',
    columns = {
        {
            kind = 'template',
            head = 'Material Required',
            id = 'material',
            template = 'Icons',
            args = { '{item}' },
            named = { text = '{item}' },
        },
        {
            kind = 'template',
            head = 'Vault Upgrade',
            id = 'vault',
            field = 'vault',
            empty = '',
            template = 'Icons',
            args = { 'Upgrade Vault {vault}' },
            named = { text = '{vault}' },
        },
        {
            kind = 'costs',
            head = 'Trade Cost',
            id = 'cost',
            formula = { field = 'cost_formula' },
            format = 'game',
            note = 'Before discounts.',
            lines = { { 'Next Trade', 'next' }, { 'Spent', 'spent' } },
            today = {
                kind = 'number',
                field = 'cost_growth',
                before = "'''Cost Growth:''' ",
                after = 'x a trade',
                format = '%.10g',
            },
        },
        {
            kind = 'plain',
            head = 'Glimbo BOGO Offer',
            id = 'bogo',
            field = 'bogo',
            cell = 'style="text-align:center"',
        },
    },
}

return T.subject('UpgradeVault', layout)