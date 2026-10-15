-- Module:Tournament: lays out the tables of Module:Tournament/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Tournament|<table>}}. The tables: seasons, divisions, loot, roster, changes.

local T = require('Module:GameTable')

local layout = {}

layout.seasons = {
    caption = 'Seasons',
    form = 'table',
    columns = {
        { kind = 'amount', head = 'Season', id = 'season', field = 'season' },
        { kind = 'plain', head = 'Start (Pacific)', id = 'start', field = 'start', empty = 'Not recorded' },
        { kind = 'plain', head = 'End (Pacific)', id = 'end', field = 'end' },
        { kind = 'plain', head = 'Major Championship Winner', id = 'major_winner', field = 'major_winner', empty = '' },
        { kind = 'plain', head = 'Gold Division Winner', id = 'gold_winner', field = 'gold_winner', empty = '' },
        { kind = 'plain', head = 'Raid First Places', id = 'raid_first', field = 'raid_first', empty = '' },
    },
}

layout.raid_seasons = {
    caption = 'Raids by Season',
    form = 'table',
    columns = {
        { kind = 'plain', head = 'Raid', id = 'raid', field = 'raid' },
        { kind = 'plain', head = 'Difficulty', id = 'difficulty', field = 'difficulty' },
        { kind = 'plain', head = 'Seasons', id = 'seasons', field = 'seasons', empty = 'Not recorded' },
    },
}


layout.divisions = {
    caption = 'Divisions, Season {season}',
    form = 'table',
    columns = {
        { kind = 'plain', head = 'Division', id = 'name', field = 'name' },
        { kind = 'number', head = 'Points Needed', id = 'points', field = 'points', commas = true },
    },
}

layout.loot = {
    caption = '{raid} Loot',
    form = 'table',
    columns = {
        { kind = 'picture', head = 'Pet', id = 'picture', field = 'picture_file', size = 48, name = 'name' },
        { kind = 'chance', head = 'Chance per Win', id = 'chance', field = 'chance' },
    },
}

layout.roster = {
    caption = '{raid} Roster',
    form = 'table',
    columns = {
        { kind = 'picture', head = 'Pet', id = 'picture', field = 'picture_file', size = 40, name = 'entry' },
        { kind = 'amount', head = 'Count', id = 'count', field = 'count' },
    },
}

layout.changes = {
    caption = '{raid} Loot Changes',
    form = 'table',
    skip_empty = true,
    columns = {
        { kind = 'plain', head = 'From', id = 'date', field = 'date' },
        {
            kind = 'list',
            head = 'Loot',
            id = 'loot',
            field = 'loot',
            each = {
                kind = 'plain',
                field = 'name',
                ['then'] = { { kind = 'chance', field = 'chance', before = ': ' } },
            },
            sep = '<br>',
        },
    },
}

layout.odds = {
    caption = '{raid} Win Chance',
    form = 'table',
    columns = {
        { kind = 'amount', head = 'Total Pet Power', id = 'power', field = 'power' },
        {
            kind = 'spread',
            field = 'chances',
            empty = '&mdash;',
            each = { kind = 'chance' },
            heads = { '10 Pets', '20 Pets', '30 Pets', '50 Pets', '75 Pets', '100 Pets', '150 Pets' },
        },
    },
}

local module = T.subject('Tournament', layout)

-- Every raid difficulty in a tab of its own, easiest first, each with its
-- loot, roster and loot changes: {{#invoke:Tournament|raids}}.
function module.raids(frame)
    local tabs = {}
    for _, raid in ipairs(T.values('Tournament', 'loot').raids or {}) do
        local parts = {}
        for _, name in ipairs({ 'loot', 'roster', 'odds', 'changes' }) do
            -- A table with no rows yet (no loot change recorded) is left out.
            local any = next(T.rows('Tournament', name, { difficulty = raid.difficulty })) ~= nil
            parts[#parts + 1] = any and frame:preprocess(
                '{{#invoke:Tournament|' .. name .. '|difficulty=' .. raid.difficulty .. '}}') or ''
        end
        tabs[#tabs + 1] = raid.raid .. ' (' .. raid.difficulty .. ')=' .. table.concat(parts, '\n')
    end
    return frame:extensionTag('tabber', '\n' .. table.concat(tabs, '\n|-|') .. '\n')
end

return module