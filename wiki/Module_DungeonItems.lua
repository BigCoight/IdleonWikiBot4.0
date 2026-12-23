-- Module:DungeonItems: lays out the tables of Module:DungeonItems/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:DungeonItems|<table>}}. The tables: items.

local T = require('Module:GameTable')

local layout = {}

layout.items = {
    template = 'RNGItem',
    columns = {
        { kind = 'plain', field = 'name' },
        {
            kind = 'level_group',
            id = 'desc',
            field = 'name',
            max = { field = 'max_level' },
            least = 1,
            body = {
                { kind = 'text', field = 'text', fill = { ['{'] = { kind = 'perLevel', field = 'curve' } },
                    under = { { kind = 'plain', field = 'capNote', small = true, italic = true } } },
                {
                    kind = 'costs',
                    formula = { field = 'cost_formula' },
                    max = { field = 'max_level' },
                    least = 1,
                },
            },
        },
        {
            kind = 'text',
            field = 'increment',
            fill = { ['{'] = { kind = 'number', field = 'per_level' } },
        },
        { kind = 'plain', field = 'rarity' },
        { kind = 'number', id = 'maxlvl', field = 'max_level', format = '%.0f' },
        { kind = 'plain', id = 'achievement', field = 'achievement' },
        { kind = 'plain', id = 'world', field = 'world' },
    },
}

return T.subject('DungeonItems', layout)