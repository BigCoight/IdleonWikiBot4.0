-- Module:TheRift: lays out the tables of Module:TheRift/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:TheRift|<table>}}. The tables: challenges, bonuses, skulls.
-- {{#invoke:TheRift|skullCalculator}} draws the Celestial Skull calculator.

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

layout.skulls = {
    caption = 'Celestial Skulls',
    class_name = 'mw-collapsible wikitable',
    columns = {
        { kind = 'number', head = 'Skull', id = 'number', field = 'number', format = '%d' },
        { kind = 'picture', head = 'colspan=2 | Monster', id = 'picture', field = 'picture_file', size = 40,
            link = false, if_exists = true },
        { kind = 'link', id = 'name', field = 'name' },
        { kind = 'amount', head = 'Deathnote Kills', id = 'kills', field = 'kills' },
        { kind = 'amount', head = 'Crystal Skulls', id = 'skulls', field = 'crystal_skulls' },
        { kind = 'chance', head = 'Crystal Skull Drop', id = 'chance', field = 'drop_chance' },
    },
}

local p = T.subject('TheRift', layout)

-- The Celestial Skull calculator: a box for the skulls claimed, and what the next skull's tasks
-- ask, each formula the bot's from the game's rule (the data page's skullCalculator).
function p.skullCalculator(frame)
    local one = T.values('TheRift', 'values').skullCalculator[1]
    return T.calculator({ name = 'skulls', inputs = one.inputs, outputs = one.outputs, frame = frame })
end

return p
