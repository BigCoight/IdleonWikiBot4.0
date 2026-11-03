-- Module:RandomEvents: lays out the tables of Module:RandomEvents/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:RandomEvents|<table>}}. The tables: events.
-- {{#invoke:RandomEvents|multiplier|<item>}}  what a picked-up dungeon currency is multiplied by,
-- as the game's rule over the terms the player sets ('Dungeon Credits',
-- 'Dungeon Credits Flurbo Edition').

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

local p = T.subject('RandomEvents', layout)

-- The rule a picked-up currency is multiplied by, for the page's own text.
function p.multiplier(frame)
    local item = mw.text.trim(frame.args[1] or '')
    local row = T.values('RandomEvents', 'values').multipliers[item]
    if row == nil then
        return '<strong class="error">RandomEvents: no multiplier for ' .. mw.text.nowiki(item) .. '</strong>'
    end
    return row.formula
end

return p