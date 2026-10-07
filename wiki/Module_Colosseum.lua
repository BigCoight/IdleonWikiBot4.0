-- Module:Colosseum: lays out the tables of Module:Colosseum/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Colosseum|<table>}}. The tables: waves, thresholds.

local T = require('Module:GameTable')

local layout = {}

layout.waves = {
    caption = '{name} Colosseum Waves',
    form = 'upgrade',
    collapsible = true,
    sortable = true,
    style = 'width:100%;',
    columns = {
        { kind = 'plain', head = 'Wave', id = 'wave', field = 'wave', align = 'center' },
        {
            kind = 'list',
            head = 'Enemy 1',
            id = 'enemy1',
            field = 'e1',
            each = {
                kind = 'choose',
                by = { field = 'kind' },
                kinds = {
                    enemy = {
                        kind = 'amount',
                        field = 'count',
                        after = 'x ',
                        ['then'] = {
                            {
                                kind = 'template',
                                id = 'enemy',
                                noted = { note = 'shown', table = 'enemies', key = 'enemy' },
                                template = 'Enemy',
                                args = { '{enemy}' },
                                named = {},
                            },
                        },
                    },
                    total = {
                        kind = 'amount',
                        field = 'count',
                        after = 'x ',
                        ['then'] = { { kind = 'picture', id = 'total', field = 'total_file', link = false } },
                    },
                },
            },
            sep = '<br>',
        },
        {
            kind = 'list',
            head = 'Enemy 2',
            id = 'enemy2',
            field = 'e2',
            each = {
                kind = 'choose',
                by = { field = 'kind' },
                kinds = {
                    enemy = {
                        kind = 'amount',
                        field = 'count',
                        after = 'x ',
                        ['then'] = {
                            {
                                kind = 'template',
                                id = 'enemy',
                                noted = { note = 'shown', table = 'enemies', key = 'enemy' },
                                template = 'Enemy',
                                args = { '{enemy}' },
                                named = {},
                            },
                        },
                    },
                    total = {
                        kind = 'amount',
                        field = 'count',
                        after = 'x ',
                        ['then'] = { { kind = 'picture', id = 'total', field = 'total_file', link = false } },
                    },
                },
            },
            sep = '<br>',
        },
        {
            kind = 'list',
            head = 'Enemy 3',
            id = 'enemy3',
            field = 'e3',
            each = {
                kind = 'choose',
                by = { field = 'kind' },
                kinds = {
                    enemy = {
                        kind = 'amount',
                        field = 'count',
                        after = 'x ',
                        ['then'] = {
                            {
                                kind = 'template',
                                id = 'enemy',
                                noted = { note = 'shown', table = 'enemies', key = 'enemy' },
                                template = 'Enemy',
                                args = { '{enemy}' },
                                named = {},
                            },
                        },
                    },
                    total = {
                        kind = 'amount',
                        field = 'count',
                        after = 'x ',
                        ['then'] = { { kind = 'picture', id = 'total', field = 'total_file', link = false } },
                    },
                },
            },
            sep = '<br>',
        },
        {
            kind = 'list',
            head = 'Enemy 4',
            id = 'enemy4',
            field = 'e4',
            each = {
                kind = 'choose',
                by = { field = 'kind' },
                kinds = {
                    enemy = {
                        kind = 'amount',
                        field = 'count',
                        after = 'x ',
                        ['then'] = {
                            {
                                kind = 'template',
                                id = 'enemy',
                                noted = { note = 'shown', table = 'enemies', key = 'enemy' },
                                template = 'Enemy',
                                args = { '{enemy}' },
                                named = {},
                            },
                        },
                    },
                    total = {
                        kind = 'amount',
                        field = 'count',
                        after = 'x ',
                        ['then'] = { { kind = 'picture', id = 'total', field = 'total_file', link = false } },
                    },
                },
            },
            sep = '<br>',
        },
    },
}

layout.thresholds = {
    caption = 'Point Thresholds',
    form = 'table',
    title = false,
    head = false,
    style = 'min-width:300px;',
    columns = {
        {
            kind = 'picture',
            head = 'Chest',
            id = 'chest',
            field = 'chest_file',
            role = 'plain',
            noted = { note = 'name', table = 'chests', key = 'chest', format = '{}.png' },
            size = 50,
            link = false,
        },
        { kind = 'amount', head = 'Score', id = 'score', field = 'score', bold = true },
        {
            kind = 'plain',
            head = 'Reward',
            id = 'reward',
            field = 'ordinal',
            ['then'] = {
                {
                    kind = 'link',
                    field = 'chest',
                    before = ' ',
                    noted = { note = 'name', table = 'chests', key = 'chest' },
                    to = { note = 'name', table = 'chests', key = 'chest', format = '#{}' },
                },
                { kind = 'plain', noted = { note = 'mark', table = 'chests', key = 'chest' } },
            },
        },
    },
}

return T.subject('Colosseum', layout)
