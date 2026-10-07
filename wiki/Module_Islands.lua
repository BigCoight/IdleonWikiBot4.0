-- Module:Islands: lays out the tables of Module:Islands/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Islands|<table>}}. The tables: costs, shimmer.

local T = require('Module:GameTable')

local layout = {}

layout.costs = {
    caption = 'Islands Unlock Cost Based On How Many Islands Been Unlocked Before',
    collapsible = true,
    columns = {
        { kind = 'picture', head = 'Island', id = 'island', field = 'island_file', name = 'island' },
        {
            kind = 'spread',
            id = 'c',
            field = 'costs',
            each = { kind = 'amount' },
            heads = { value = 'c_heads' },
        },
    },
}

-- The headings of threshold, most were computed from the data: read them from T.values.
layout.shimmer = {
    caption = 'Possible Shimmer Island Challenges',
    collapsible = true,
    columns = {
        { kind = 'plain', head = 'Challenge', id = 'challenge', field = 'challenge' },
        { kind = 'amount', head = { value = 'threshold_head' }, id = 'threshold', field = 'threshold' },
        { kind = 'amount', head = { value = 'most_head' }, id = 'most', field = 'score_for_most' },
    },
}

return T.subject('Islands', layout)
