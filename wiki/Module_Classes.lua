-- Module:Classes: lays out the tables of Module:Classes/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Classes|<table>}}. The tables: family, breakpoints, arcaneCrystal, masters.

local T = require('Module:GameTable')

local layout = {}

layout.family = {
    caption = 'Family Bonuses',
    collapsible = true,
    style = 'margin:0; min-width:65%;',
    columns = {
        {
            kind = 'template',
            head = 'Class',
            id = 'class',
            template = 'ClassIcon',
            args = { '{class}' },
            named = { size = '38' },
        },
        {
            kind = 'text',
            head = 'Family Bonus',
            id = 'bonus',
            field = 'text',
            screen = 'Classes Family',
            fill = {
                ['{'] = {
                    kind = 'choose',
                    by = { field = 'curve_kind' },
                    kinds = {
                        curve = { kind = 'perLevel', field = 'curve', bold = true },
                        text = { kind = 'plain', field = 'curve_text', bold = true },
                    },
                },
            },
            under = { { kind = 'plain', field = 'capNote', small = true, italic = true } },
        },
        { kind = 'number', head = 'Counts From Lv', id = 'from', field = 'from', format = '%d' },
    },
}

layout.breakpoints = {
    caption = 'Breakpoints',
    collapsible = true,
    per_row = 2,
    columns = {
        { kind = 'number', head = 'Points', id = 'points', field = 'points', format = '%d' },
        { kind = 'amount', head = 'Level', id = 'level', field = 'level' },
    },
}

layout.arcaneCrystal = {
    caption = 'Required Kills To Level Up Bonus',
    collapsible = true,
    at_level = { name = 'arcaneCrystal', label = 'Kills', least = 0, outputs = { { 'Bonus', { value = 'bonus' } } } },
    columns = {
        { kind = 'number', head = 'Bonus', id = 'bonus', field = 'multiplier', format = '%.3fx' },
        { kind = 'amount', head = 'Kills Diff.', id = 'diff', field = 'diff' },
        { kind = 'amount', head = 'Total Kills', id = 'total', field = 'kills' },
    },
}

layout.masters = {
    caption = 'All Tasks',
    columns = {
        {
            kind = 'picture',
            head = 'Class',
            id = 'class',
            field = 'class_file',
            size = 32,
            name = 'master',
            name_link = true,
        },
        { kind = 'text', head = 'The Inner Voice', id = 'voice', field = 'line' },
        { kind = 'note', head = 'Task', id = 'task' },
        { kind = 'note', head = 'Notes', id = 'notes' },
    },
}

return T.subject('Classes', layout)
