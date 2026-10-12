-- Module:BirthdayCard: lays out the tables of Module:BirthdayCard/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:BirthdayCard|<table>}}. The tables: drops, talent.

local T = require('Module:GameTable')

local layout = {}

layout.drops = {
    caption = 'Birthday Card Drops',
    form = 'table',
    columns = {
        {
            kind = 'choose',
            head = 'Drop',
            id = 'item',
            by = { field = 'drop_kind' },
            kinds = {
                recipe = { kind = 'item', field = 'item', after = ' recipe' },
                item = { kind = 'item', field = 'item', quantity = { kind = 'amount', field = 'quantity' } },
            },
        },
        { kind = 'chance', head = 'Chance', id = 'chance', field = 'chance' },
    },
}

layout.talent = {
    caption = "It's Your Birthday Droptable",
    form = 'table',
    columns = {
        { kind = 'item', head = 'Drop', id = 'item', field = 'item' },
        { kind = 'chance', head = 'Chance', id = 'chance', field = 'chance' },
    },
}

local p = T.subject('BirthdayCard', layout)

-- The talent's table, then how often a gift drops more than once.
local talent = p.talent
p.talent = function(frame)
    local values = T.values('BirthdayCard', 'talent')
    return talent(frame) .. frame:preprocess("\n\nEach roll drops its item {{Numdisplay|" .. values.double_times ..
        "}} times at a {{Chancedisplay|" .. values.double_chance .. "}} chance, once otherwise.")
end

return p
