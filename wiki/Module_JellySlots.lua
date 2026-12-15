-- Module:JellySlots: lays out the tables of Module:JellySlots/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:JellySlots|<table>}}. The tables: sources, free, plots.

local T = require('Module:GameTable')

local layout = {}

-- Where each kind of source is listed.
local SOURCE = {
    upgrade = { kind = 'link', field = 'title', to = 'Jelly#Upgrades' },
    obstruction = { kind = 'link', field = 'title', to = 'Jelly#Obstructions' },
    ['legend talent'] = { kind = 'link', field = 'title', to = 'Legend Talents' },
    ['event shop'] = { kind = 'link', field = 'title', to = 'Events/Shop' },
    bundle = {
        kind = 'picture',
        field = 'picture',
        params = 'x24px',
        link = 'Gem Shop',
        if_exists = true,
        ['then'] = { { kind = 'link', field = 'kind', to = 'Gem Shop', before = ' Gem Shop ' } },
    },
}

-- The purchases a source allows, by when it gives them.
local UP_TO = { { kind = 'amount', field = 'cap', before = ', up to +' } }
local PURCHASES = {
    level = { kind = 'amount', field = 'each', before = '+', after = ' per level', ['then'] = UP_TO },
    levels = { kind = 'amount', field = 'per', before = '+1 per ', after = ' levels', ['then'] = UP_TO },
    removed = { kind = 'amount', field = 'each', before = '+', after = ' once removed' },
    bought = { kind = 'amount', field = 'each', before = '+', after = ' once bought' },
    owned = { kind = 'plain', field = 'how', draw = function() return '+1 once bought' end },
}

layout.sources = {
    caption = 'Slot Purchases',
    form = 'table',
    columns = {
        { kind = 'choose', head = 'Source', id = 'source', by = { field = 'kind' }, kinds = SOURCE },
        { kind = 'choose', head = 'Slot Purchases', id = 'purchases', by = { field = 'how' }, kinds = PURCHASES },
    },
}

-- When a group of free slots opens.
local OPENED = {
    start = { kind = 'plain', field = 'source', draw = function() return 'At the start' end },
    obstruction = { kind = 'amount', field = 'number', before = 'Obstruction ', after = ' removed' },
}

layout.free = {
    caption = 'Slots Opened for Free',
    form = 'table',
    columns = {
        { kind = 'choose', head = 'Opened', id = 'opened', by = { field = 'source' }, kinds = OPENED },
        {
            kind = 'list',
            head = 'Slots',
            id = 'slots',
            field = 'slots',
            each = { kind = 'plain' },
            sep = ', ',
        },
    },
}

layout.plots = {
    caption = 'Plots',
    form = 'table',
    columns = {
        { kind = 'amount', head = 'Plot', id = 'number', field = 'number' },
        { kind = 'amount', head = 'Across', id = 'across', field = 'across' },
        { kind = 'amount', head = 'Down', id = 'down', field = 'down' },
        { kind = 'amount', head = 'First Slot', id = 'first', field = 'first_slot' },
    },
}

return T.subject('JellySlots', layout)
