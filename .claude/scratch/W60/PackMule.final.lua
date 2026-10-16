-- Module:PackMule: lays out the tables of Module:PackMule/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:PackMule|<table>}}. The tables: levels, crafts, materials.

local T = require('Module:GameTable')

local layout = {}

layout.levels = {
    caption = 'Levels',
    form = 'table',
    columns = {
        { kind = 'amount', head = 'Level', id = 'level', field = 'level' },
        { kind = 'amount', head = 'Items', id = 'items', field = 'items' },
        { kind = 'amount', head = 'Smithing Level, Fewest Materials', id = 'fewest', field = 'fewest' },
        { kind = 'amount', head = 'Smithing Level, Lowest Level First', id = 'lowest', field = 'lowest' },
        {
            kind = 'amount',
            head = 'Smithing Level, Up to Tab 2',
            id = 'tab2',
            field = 'tab2',
            empty = '&mdash;',
        },
        {
            kind = 'amount',
            head = 'Smithing Level, Up to Tab 3',
            id = 'tab3',
            field = 'tab3',
            empty = '&mdash;',
        },
        {
            kind = 'amount',
            head = 'Smithing Level, Up to Tab 4',
            id = 'tab4',
            field = 'tab4',
            empty = '&mdash;',
        },
    },
}

layout.crafts = {
    caption = '{list}',
    form = 'upgrade',
    columns = {
        { kind = 'item', head = 'Item', id = 'item', field = 'item' },
        { kind = 'amount', head = '#', id = 'order', field = 'order' },
        { kind = 'amount', head = 'Smithing Level', id = 'smithing', field = 'smithing' },
        { kind = 'amount', head = 'Task Level', id = 'reaches', field = 'reaches', empty = '' },
        {
            kind = 'list',
            head = 'Materials',
            id = 'materials',
            field = 'materials',
            each = {
                kind = 'amount',
                field = 'quantity',
                after = 'x&#32;',
                ['then'] = {
                    {
                        kind = 'picture',
                        id = 'ingredient',
                        field = 'ingredient_file',
                        size = 24,
                        name = 'item',
                        name_link = true,
                    },
                },
            },
            sep = '<br>',
        },
    },
}

layout.materials = {
    caption = '{list}',
    form = 'upgrade',
    across = 6,
    columns = {
        { kind = 'item', head = 'Material', id = 'item', field = 'item' },
        { kind = 'amount', head = 'Quantity', id = 'quantity', field = 'quantity', before = 'x' },
    },
}

-- A material's card: the item on the left, how many on the right, never wrapped.
layout.materials.card = function(row, cells, level)
    return '<div style="display:flex;align-items:center;justify-content:space-between;gap:8px">' .. cells.item ..
        '<span style="white-space:nowrap;flex-shrink:0">' .. cells.quantity .. '</span></div>'
end

return T.subject('PackMule', layout)
