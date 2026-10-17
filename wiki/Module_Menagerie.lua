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

-- The rank calculator: a page field (outside any gtc-container), so every field
-- in the ranks table can read it by name, as the Justice monument's case box is.
-- Until a rank is typed each line shows the game's formula (the data page's
-- <name>_note) and the table counts from rank 0.
local RANK = 'menagerieRank'
local RANK_VALUES = T.values('Menagerie', 'ranks')
local RANK_OUTPUTS = {
    { 'Shells for the next rank', 'shells_for_the_next_rank' },
    { 'Shells spent reaching it', 'shells_spent_reaching_it' },
    { 'Unlocks open', 'unlocks_open' },
    { 'Boosts open', 'boosts_open' },
}
local PANEL = 'margin:0.5em 0.75em;padding:6px 10px;border:1px solid var(--accent-1);border-radius:3px;' ..
    'background-color:var(--base-2)'

local function field(id, formula, note)
    return '<span class="gtc-field" id="gtc-field-' .. id .. '" data-calculator-type="plain" data-calculator-formula="' ..
        mw.text.encode(formula) .. '" data-calculator-format="game" data-calculator-note="' .. mw.text.encode(note) ..
        '">' .. mw.text.nowiki(note) .. '</span>'
end

local function rankBox()
    local out = { '<div class="gt-page-input" style="' .. PANEL .. '">',
        "<div>'''Rank calculator'''</div>",
        "<div>Type your Menagerie Rank. The lines below, and the table's Shells to Reach column, change to " ..
        'what they are at that rank.</div>',
        "<div class=\"gt-level\">'''Rank''' <span class=\"gtc-field\" id=\"gtc-field-" .. RANK ..
        '" data-calculator-type="number" data-calculator-placeholder="Rank" data-calculator-min="0"' ..
        ' data-calculator-size="6" style="font:inherit;font-weight:bold;color:inherit;background-color:var(--base-1);' ..
        'border:1px solid var(--contrast-3);border-radius:12px;padding:1px 4px 1px 8px;line-height:1.4"></span></div>' }
    for at, output in ipairs(RANK_OUTPUTS) do
        local formula = RANK_VALUES[output[2]]
        if formula then
            out[#out + 1] = "<div>'''" .. output[1] .. ":''' " .. field(RANK .. '_' .. at,
                'atlevel(' .. RANK .. ', ' .. formula .. ')', RANK_VALUES[output[2] .. '_note'] or '') .. '</div>'
        end
    end
    out[#out + 1] = "<div><small>Until a rank is typed, each line shows the game's formula and the table " ..
        'counts from rank 0.</small></div></div>[[Category:Pages using gadget GameCalculator]]'
    return table.concat(out)
end

-- A rank's Shells to Reach: the Shells spent reaching it, less those spent
-- reaching the typed rank.
local function toReach(row)
    local spent = RANK_VALUES.shells_for_the_next_rank
    local total = string.format('%d', row.total_shells)
    if not spent then return total end
    return field('reach' .. string.format('%d', row.rank),
        'max(0, ' .. total .. ' - atlevel(' .. RANK .. ', sumlevels(0, L, ' .. spent .. ')))', total)
end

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
        { kind = 'amount', head = 'Shells to Reach', id = 'total_shells', field = 'total_shells',
            draw = function(row) return toReach(row) end },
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

local p = T.subject('Menagerie', layout)
local drawRanks = p.ranks
-- The box sits inside the table's frame, under its caption, and folds with it;
-- where the frame is not found it is drawn above the table.
local FRAME = '<div class="mw-collapsible-content">'
function p.ranks(frame)
    local box, drawn = rankBox(), drawRanks(frame)
    local at = drawn:find(FRAME, 1, true)
    if not at then return box .. drawn end
    local after = at + #FRAME
    return drawn:sub(1, after - 1) .. box .. drawn:sub(after)
end

return p