-- Module:Menagerie: lays out the tables of Module:Menagerie/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Menagerie|<table>}}. The tables: missions, unlocks, boosts, ranks.

local T = require('Module:GameTable')

local layout = {}

layout.missions = {
    caption = 'Missions',
    form = 'table',
    columns = {
        { kind = 'amount', head = 'Slot', id = 'number', field = 'number' },
        { kind = 'picture', head = 'Icon', id = 'picture', field = 'picture_file', size = 40 },
        {
            kind = 'text',
            head = 'Mission',
            id = 'text',
            field = 'text',
            fill = {
                ['{'] = { kind = 'perLevel', field = 'requirement' },
                ['$'] = { kind = 'perLevel', field = 'requirement', before = '10<sup>', after = '</sup>' },
            },
        },
        {
            kind = 'number',
            head = 'Requirement',
            id = 'base',
            field = 'base',
            commas = true,
            under = { { kind = 'plain', field = 'unit', small = true } },
        },
        { kind = 'number', head = 'Increase per Claim', id = 'step', field = 'step', commas = true },
    },
}

layout.unlocks = {
    caption = 'Unlocks',
    title = 'text',
    columns = {
        { kind = 'picture', head = 'Icon', id = 'picture', field = 'picture_file', size = 56 },
        {
            kind = 'text',
            head = 'Unlock',
            id = 'text',
            field = 'text',
            fill = { ['$'] = { kind = 'number', field = 'odds', commas = true } },
        },
        { kind = 'amount', head = 'Lumi Rank', id = 'rank', field = 'rank' },
        { kind = 'text', head = 'Details', id = 'hover', field = 'hover', empty = '' },
        { kind = 'number', head = 'Cost', id = 'cost', field = 'cost', after = ' Lumi', commas = true },
    },
}

layout.boosts = {
    caption = 'Boosts',
    title = 'text',
    columns = {
        { kind = 'picture', head = 'Icon', id = 'picture', field = 'picture_file', size = 56 },
        {
            kind = 'text',
            head = 'Boost',
            id = 'text',
            field = 'text',
            fill = {
                ['{'] = { kind = 'perLevel', field = 'per_level' },
                ['}'] = { kind = 'perLevel', field = 'per_level', form = 'multi' },
            },
        },
        { kind = 'amount', head = 'Lumi Rank', id = 'rank', field = 'rank' },
        {
            kind = 'costs',
            head = 'Cost',
            id = 'cost',
            formula = { field = 'cost_formula' },
            format = 'full',
            unit = ' Lumi',
            today = { kind = 'number', field = 'first_cost', after = ' Lumi', commas = true },
        },
    },
}

layout.ranks = {
    caption = 'Menagerie Rank',
    form = 'table',
    level = false,
    at_level = {
        name = 'menagerieRank',
        label = 'Rank',
        least = 0,
        outputs = {
            { 'Shells for the next rank', { value = 'shells_for_the_next_rank' } },
            { 'Shells spent reaching it', { value = 'shells_spent_reaching_it' } },
            { 'Unlocks open', { value = 'unlocks_open' } },
            { 'Boosts open', { value = 'boosts_open' } },
        },
    },
    columns = {
        { kind = 'amount', head = 'Rank', id = 'rank', field = 'rank' },
        { kind = 'amount', head = 'Shells to Next Rank', id = 'shells', field = 'shells' },
        { kind = 'amount', head = 'Shells Spent', id = 'total_shells', field = 'total_shells' },
        {
            kind = 'text',
            head = 'Unlock Opened',
            id = 'unlock_text',
            field = 'unlock_text',
            empty = '',
            fill = { ['$'] = { kind = 'number', field = 'unlock_odds', commas = true } },
        },
        {
            kind = 'text',
            head = 'Boost Opened',
            id = 'boost_text',
            field = 'boost_text',
            empty = '',
            fill = {
                ['{'] = { kind = 'perLevel', field = 'boost_per_level' },
                ['}'] = { kind = 'perLevel', field = 'boost_per_level', form = 'multi' },
            },
        },
    },
}

return T.subject('Menagerie', layout)
