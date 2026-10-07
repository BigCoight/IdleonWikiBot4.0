-- Module:Button: lays out the tables of Module:Button/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Button|<table>}}. The tables: presses.

local T = require('Module:GameTable')

local layout = {}

layout.presses = {
    caption = 'Button Presses',
    collapsible = true,
    style = 'text-align:center',
    columns = {
        { kind = 'plain', head = 'Button Press #', id = 'press', field = 'press' },
        {
            kind = 'text',
            head = 'Description',
            id = 'task',
            field = 'task_text',
            noted = { note = 'text', table = 'tasks', key = 'task' },
            fill = { ['{'] = { kind = 'amount', field = 'requirement' } },
        },
        {
            kind = 'amount',
            head = 'Bonus',
            id = 'bonus',
            field = 'per_press',
            before = { field = 'head_before' },
            after = { field = 'head_after' },
            ['then'] = {
                {
                    kind = 'plain',
                    field = 'bonus_name',
                    before = ' ',
                    noted = { note = 'name', table = 'bonuses', key = 'bonus' },
                },
            },
        },
    },
}

return T.subject('Button', layout)
