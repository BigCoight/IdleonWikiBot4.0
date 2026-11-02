-- Module:Construction: lays out the tables of Module:Construction/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Construction|<table>}}. The tables: flags, tinyFlags, tinyCogs, jewelCogs, basicCogs, boostCogs, boostBonuses, refineryRanks, salts.

local T = require('Module:GameTable')

local layout = {}

layout.flags = {
    caption = 'Flags',
    head = false,
    style = 'text-align:center;',
    head_rows = { value = 'head_rows' },
    columns = {
        {
            kind = 'spread',
            id = 'c',
            field = 'slots',
            each = {
                kind = 'choose',
                by = { field = 'kind' },
                kinds = {
                    open = { kind = 'plain', empty = 'X' },  -- an open slot
                    requirement = { kind = 'amount', field = 'requirement' },
                },
            },
            heads = { value = 'c_heads' },
        },
    },
}

layout.tinyFlags = {
    caption = 'Tiny Flags',
    head = false,
    style = 'text-align:center;',
    head_rows = { value = 'head_rows' },
    columns = {
        {
            kind = 'spread',
            id = 'c',
            field = 'slots',
            each = {
                kind = 'choose',
                by = { field = 'kind' },
                kinds = {
                    open = { kind = 'plain', empty = 'X' },  -- an open slot
                    requirement = { kind = 'amount', field = 'requirement' },
                },
            },
            heads = { value = 'c_heads' },
        },
    },
}

layout.tinyCogs = {
    caption = 'Tiny Cog Tiers',
    form = 'table',
    style = 'text-align:center;',
    columns = {
        { kind = 'plain', head = 'Tier', id = 'tier', field = 'tier_shown' },
        { kind = 'chance', head = 'Chance', id = 'chance', field = 'chance' },
        -- The chances once the Menagerie unlock that adds a climb is owned.
        { kind = 'chance', head = 'With the Menagerie unlock', id = 'chance_unlocked', field = 'chance_unlocked' },
        -- The chances at the start cap, the most any start bonus gives.
        { kind = 'chance', head = 'With the most start bonus', id = 'chance_most', field = 'chance_most' },
        {
            kind = 'spread',
            id = 'k',
            field = 'multipliers',
            each = { kind = 'plain' },
            heads = { value = 'k_heads' },
        },
    },
}

layout.jewelCogs = {
    caption = 'Jewel Cogs',
    columns = {
        { kind = 'picture', head = 'Type', id = 'type', field = 'type_file', name = 'name' },
        { kind = 'chance', head = 'Chance', id = 'chance', field = 'chance' },
        { kind = 'chance', head = 'Chance or Better', id = 'better', field = 'chance_or_better' },
        {
            kind = 'choose',
            head = 'Boost Bonus',
            id = 'boost',
            by = { field = 'boost_kind' },
            kinds = {
                range = {
                    kind = 'amount',
                    field = 'boost_low',
                    ['then'] = { { kind = 'amount', field = 'boost_high', before = '–', after = '%' } },
                },
                none = { kind = 'plain', field = 'boost_none' },
            },
        },
    },
}

layout.basicCogs = {
    caption = 'Basic Cogs',
    form = 'table',
    collapsible = true,
    style = 'text-align: center; width:100%;',
    columns = {
        { kind = 'plain', head = 'Type', id = 'type', field = 'type' },
        {
            kind = 'spread',
            id = 't',
            field = 'tiers',
            each = {
                kind = 'choose',
                by = { field = 'kind' },
                kinds = {
                    cog = { kind = 'picture', id = 'cog', field = 'cog_file', size = 45, link = false },
                    none = { kind = 'plain', field = 'text' },
                },
            },
            heads = { value = 't_heads' },
        },
    },
}

layout.boostCogs = {
    caption = 'Boost Cogs',
    form = 'table',
    collapsible = true,
    style = 'text-align: center; width:100%;',
    columns = {
        { kind = 'plain', head = 'Type', id = 'type', field = 'type' },
        {
            kind = 'spread',
            id = 't',
            field = 'tiers',
            each = {
                kind = 'choose',
                by = { field = 'kind' },
                kinds = {
                    cog = {
                        kind = 'amount',
                        field = 'pct',
                        after = '%',
                        ['then'] = {
                            {
                                kind = 'picture',
                                id = 'cog',
                                field = 'cog_file',
                                before = ' ',
                                size = 45,
                                link = false,
                            },
                        },
                    },
                    none = { kind = 'plain', field = 'text' },
                },
            },
            heads = { value = 't_heads' },
        },
        { kind = 'picture', head = 'Boost Area', id = 'area', field = 'area_file', link = false },
    },
}

layout.boostBonuses = {
    caption = 'Boost Bonuses',
    form = 'table',
    collapsible = true,
    columns = {
        { kind = 'plain', head = 'Type', id = 'type', field = 'label' },
        {
            kind = 'list',
            head = 'Chance',
            id = 'chance',
            field = 'chances',
            each = {
                kind = 'plain',
                field = 'tier',
                after = ': ',
                ['then'] = { { kind = 'amount', field = 'pct', after = '%' } },
            },
            sep = '<br />',
        },
        {
            kind = 'list',
            head = 'Strength',
            id = 'strength',
            field = 'ranges',
            each = {
                kind = 'plain',
                field = 'tier',
                after = ': ',
                ['then'] = {
                    { kind = 'amount', field = 'low', after = '-' },
                    { kind = 'amount', field = 'high', after = '%' },
                },
            },
            sep = '<br />',
        },
    },
}

layout.refineryRanks = {
    caption = 'Refinery Salt Production',
    form = 'table',
    collapsible = true,
    style = 'text-align:center;',
    columns = {
        { kind = 'number', head = 'Rank', id = 'rank', field = 'rank', format = '%d★' },
        { kind = 'amount', head = 'Cost Multi.', id = 'cost', field = 'cost_multi', after = 'x' },
        { kind = 'amount', head = 'Power/Cycle', id = 'cycle', field = 'per_cycle', after = 'x' },
        { kind = 'amount', head = 'Power Cap', id = 'cap', field = 'cap' },
        { kind = 'amount', head = 'Cycles to Rank', id = 'cycles', field = 'cycles' },
        { kind = 'amount', head = 'Efficiency', id = 'efficiency', field = 'efficiency', after = '%' },
    },
}

layout.salts = {
    caption = 'Refinery',
    form = 'upgrade',
    collapsible = true,
    sortable = true,
    style = 'clear:left; width:100%;',
    columns = {
        { kind = 'item', head = 'Salt Tier', id = 'salt', field = 'salt' },
        {
            kind = 'spread',
            id = 'r',
            field = 'costs',
            each = {
                kind = 'amount',
                field = 'quantity',
                ['then'] = {
                    {
                        kind = 'picture',
                        id = 'item',
                        field = 'item_file',
                        before = ' ',
                        size = 50,
                        link = { field = 'item' },
                    },
                },
            },
            heads = { value = 'r_heads' },
        },
        {
            kind = 'amount',
            head = 'Unlock Cost',
            id = 'unlock',
            field = 'unlock',
            empty = '',
            ['then'] = {
                {
                    kind = 'picture',
                    id = 'unlock_salt',
                    field = 'unlock_salt_file',
                    before = ' ',
                    size = 50,
                    link = { field = 'unlock_salt' },
                },
            },
        },
    },
}

local p = T.subject('Construction', layout)
local drawTinyCogs = p.tinyCogs

local function num(v)
    return string.format('%g', v)
end

-- How a cog's start tier is rolled and what raises it, from the roll the data publishes.
local function startBonus(start)
    if not start then
        return ''
    end
    local square, jelly = start.square, start.jelly
    -- The unlock raises either the number of climbs or the tier a cog may reach, by build.
    local climbs, ceiling = num(start.climbs) .. ' climbs', 'T' .. num(start.tierCap + 1)
    if start.unlockRaises == 'climbs' then
        climbs = climbs .. ' (one more with the Menagerie unlock above)'
    elseif start.unlockRaises == 'cap' then
        ceiling = ceiling .. ' (T' .. num(start.tierCap + 2) .. ' with the Menagerie unlock above)'
    end
    local lines = {
        "'''Start bonus.''' A new Tiny Cog's tier is rolled as <code>Start = floor(min(" .. num(start.startCap) ..
            ', random + Bonus ÷ 100))</code> tiers above T1, then one tier more for each climb: up to ' ..
            climbs .. ', each taken at ' ..
            num(start.climbChance * 100) .. '% and ending at the first miss, to at most ' .. ceiling ..
            '. At ' .. num(start.startCap * 100) .. '% or more every cog starts at T' .. num(start.startCap + 1) ..
            ', which the last column shows' ..
            (start.unlockRaises == 'cap' and ' with the unlock owned: without a start bonus no cog passes T' ..
                num(start.climbs + 1) .. ', so the unlock matters only with one' or '') .. '.',
        '',
        'The start bonus adds:',
        "* [[Research]] square ''" .. square.name .. "'': +" .. num(square.perLevel) .. '% per level, up to level ' ..
            num(square.maxLevel) .. (start.shapes and ('; a research shape over it multiplies it by ' ..
            num(start.shapes[1]) .. 'x to ' .. num(start.shapes[2]) .. 'x') or '') ..
            ', and the multiplier of all Research Grid bonuses multiplies it too.',
        "* [[Jelly Operator]] obstruction ''" .. jelly.name .. "'': +" .. num(jelly.bonus) .. '%.',
    }
    return '\n' .. table.concat(lines, '\n') .. '\n'
end

-- The tiers, under a line naming the Menagerie unlock the second chance column is for, and over
-- what raises a cog's start.
function p.tinyCogs(frame)
    local first = T.rows('Construction', 'tinyCogs')[1]
    local intro = ''
    if first and first.unlock_text then
        intro = "The third column is the chance once the [[Luminous Menagerie#Unlocks|Luminous Menagerie]] unlock ''" ..
            first.unlock_text .. "'' (Lumi Rank " .. string.format('%d', first.unlock_rank) .. ') is owned.\n\n'
    end
    return intro .. drawTinyCogs(frame) .. startBonus(T.values('Construction', 'tinyCogs').start)
end

return p
