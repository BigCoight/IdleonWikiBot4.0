-- Module:RandomEvents: lays out the tables of Module:RandomEvents/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:RandomEvents|<table>}}. The tables: events.

local T = require('Module:GameTable')

local layout = {}

layout.events = {
    caption = 'Possible Events',
    columns = {
        {
            kind = 'picture',
            head = 'Event',
            id = 'picture',
            field = 'picture_file',
            noted = { note = 'event', format = 'RE - {}.png' },
            params = { note = 'event' },
        },
        {
            kind = 'list',
            head = 'Unique Rewards',
            id = 'rewards',
            field = 'rewards',
            each = {
                kind = 'item',
                field = 'item',
                ['then'] = { { kind = 'chance', field = 'chance', before = ' (', after = ')' } },
            },
            sep = ', ',
        },
        {
            kind = 'chance', head = 'Dungeon Credits (Base Chance)', id = 'credits', field = 'credit_chance',
            empty = '&mdash;',
            ['then'] = { { kind = 'number', field = 'credit_quantity', before = ' &times; ' } },
        },
        {
            kind = 'chance', head = 'Flurbos (Base Chance)', id = 'flurbos', field = 'flurbo_chance',
            empty = '&mdash;',
            ['then'] = { { kind = 'number', field = 'flurbo_quantity', before = ' &times; ' } },
        },
        { kind = 'note', head = 'Task', id = 'task' },
    },
}

return T.subject('RandomEvents', layout)
