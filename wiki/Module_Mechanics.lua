-- Module:Mechanics: lays out the tables of Module:Mechanics/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Mechanics|<table>}}. The tables: drops, giants, library, slots.
-- {{#invoke:Mechanics|dropRate}} draws the calculator of the drops a kill gives at any drop rate.

local T = require('Module:GameTable')

local layout = {}

layout.drops = {
    caption = 'Drops a Kill by Drop Rate',
    columns = {
        { kind = 'plain', head = 'Drop Rate', id = 'rate', field = 'rate' },
        { kind = 'amount', head = 'A 50% Drop', id = 'half', field = 'half' },
        { kind = 'amount', head = 'A 100% Drop', id = 'whole', field = 'whole' },
    },
}

layout.giants = {
    caption = 'Spawn Chance',
    collapsible = true,
    style = 'min-width:400px;',
    columns = {
        { kind = 'number', head = 'Spawn Count', id = 'count', field = 'spawned', format = '%d' },
        { kind = 'chance', head = 'Spawn Chance', id = 'chance', field = 'chance' },
    },
}

layout.library = {
    caption = 'VIP Bookshelf',
    columns = {
        {
            kind = 'template',
            head = 'Talent',
            id = 'talent',
            template = 'TalentIcon',
            args = { '{talent}', 'Special Talents', 'y' },
            named = {},
        },
        {
            kind = 'amount',
            head = 'VIP Membership % Required',
            id = 'membership',
            field = 'membership',
            after = '%',
            align = 'center',
        },
    },
}

layout.slots = {
    caption = 'Character Slot Unlocks',
    form = 'table',
    style = 'text-align: center;',
    columns = {
        { kind = 'plain', head = 'Character', id = 'what', field = 'what', bold = true },
        {
            kind = 'spread',
            id = 's',
            field = 'levels',
            each = { kind = 'amount', field = 'value', empty = 'N/A' },
            heads = { value = 's_heads' },
        },
    },
}

local p = T.subject('Mechanics', layout)

-- The drops a kill gives on average at any drop rate, from a box for the rate (the data page's
-- dropRate), each formula the bot's from the game's rule and in words.
function p.dropRate(frame)
    local one = T.values('Mechanics', 'values').dropRate[1]
    return frame:preprocess(T.calculator({ name = 'dropRate', inputs = one.inputs, outputs = one.outputs, frame = frame }))
end

return p
