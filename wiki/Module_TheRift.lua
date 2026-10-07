-- Module:TheRift: lays out the tables of Module:TheRift/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:TheRift|<table>}}. The tables: challenges, bonuses.

local T = require('Module:GameTable')

local layout = {}

layout.challenges = {
    caption = 'Rift Challenges',
    class_name = 'mw-collapsible wikitable mw-collapsed',
    columns = {
        { kind = 'number', head = 'Level', id = 'level', field = 'level', format = '%d' },
        {
            kind = 'picture',
            head = 'colspan=2 | Enemy',
            id = 'picture',
            field = 'picture_file',
            size = 40,
            link = false,
        },
        { kind = 'link', id = 'name', field = 'monster' },
        { kind = 'amount', head = 'Base HP', id = 'health', field = 'health' },
        { kind = 'plain', head = 'Task', id = 'task', field = 'task_text' },
    },
}

layout.bonuses = {
    caption = 'List of Bonuses',
    class_name = 'mw-collapsible wikitable',
    columns = {
        { kind = 'number', head = 'Unlock Level', id = 'level', field = 'opens_at', format = '%d' },
        { kind = 'picture', head = 'Icon', id = 'icon', field = 'icon_file', link = false, if_exists = true },
        { kind = 'link', head = 'Bonus', id = 'bonus', field = 'name', to = { note = 'link' } },
        {
            kind = 'text',
            head = 'Description',
            id = 'description',
            field = 'description',
            empty = '',
            under = { { kind = 'plain', noted = { note = 'after' } } },
        },
    },
}

return T.subject('TheRift', layout)
