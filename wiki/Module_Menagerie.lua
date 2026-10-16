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

-- Lumi is a currency: its coin, as the game draws it after a price, sits before
-- every Lumi figure, as a coin does before its count.
local LUMI = '[[File:Lumi Text Icon.png|link=Luminous Menagerie#Lumi|alt=Lumi]]'

local layout = {}

layout.missions = {
    caption = 'Missions',
    form = 'table',
    -- Wide enough for the box's placeholder, Claim, beside the calculator's icon.
    digits = 6,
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
            fill = { ['$'] = { kind = 'amount', field = 'odds' } },
        },
        { kind = 'amount', head = 'Lumi Rank', id = 'rank', field = 'rank' },
        { kind = 'text', head = 'Details', id = 'hover', field = 'hover', empty = '' },
        { kind = 'amount', head = 'Cost', id = 'cost', field = 'cost', before = LUMI },
    },
}

layout.boosts = {
    caption = 'Boosts',
    title = false,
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
            format = 'game',
            prefix = LUMI,
            today = { kind = 'amount', field = 'first_cost', before = LUMI },
        },
    },
}

layout.ranks = {
    caption = 'Menagerie Rank',
    form = 'table',
    level = false,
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
            fill = { ['$'] = { kind = 'amount', field = 'unlock_odds' } },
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

-- The rank box over the ranks table: a rank typed in, then each output on its own
-- line. Until a rank is typed a line shows its formula (the data page's
-- <name>_note); the GameCalculator gadget then writes the value at that rank.
local RANK_OUTPUTS = {
    { 'Shells for the next rank', 'shells_for_the_next_rank' },
    { 'Shells spent reaching it', 'shells_spent_reaching_it' },
    { 'Unlocks open', 'unlocks_open' },
    { 'Boosts open', 'boosts_open' },
}

local function rankBox(values)
    local box = 'atmenagerieRank'
    local out = { '<div class="gt-at gtc-container" style="margin:0.5em 0.75em">',
        "<div class=\"gt-level\">'''Menagerie Rank''' <span class=\"gtc-field\" id=\"gtc-field-" .. box ..
        '" data-calculator-type="number" data-calculator-placeholder="Rank" data-calculator-min="0"' ..
        ' data-calculator-size="6" style="font:inherit;font-weight:bold;color:inherit;background-color:var(--base-1);' ..
        'border:1px solid var(--contrast-3);border-radius:12px;padding:1px 4px 1px 8px;line-height:1.4"></span></div>' }
    for at, output in ipairs(RANK_OUTPUTS) do
        local formula, note = values[output[2]], values[output[2] .. '_note'] or ''
        if formula then
            out[#out + 1] = "<div>'''" .. output[1] .. ":''' <span class=\"gtc-field\" id=\"gtc-field-" .. box ..
                '_' .. at .. '" data-calculator-type="plain" data-calculator-formula="atlevel(' .. box .. ', ' ..
                mw.text.encode(formula) .. ')" data-calculator-format="game" data-calculator-note="' ..
                mw.text.encode(note) .. '">' .. mw.text.nowiki(note) .. '</span></div>'
        end
    end
    out[#out + 1] = '</div>[[Category:Pages using gadget GameCalculator]]'
    return table.concat(out)
end

local p = T.subject('Menagerie', layout)
local drawRanks = p.ranks
-- The box sits inside the table's frame, under its caption, and folds with it;
-- where the frame is not found it is drawn above the table.
local FRAME = '<div class="mw-collapsible-content">'
function p.ranks(frame)
    local box, drawn = rankBox(T.values('Menagerie', 'ranks')), drawRanks(frame)
    local at = drawn:find(FRAME, 1, true)
    if not at then return box .. drawn end
    local after = at + #FRAME
    return drawn:sub(1, after - 1) .. box .. drawn:sub(after)
end

return p