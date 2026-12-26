-- Module:Menagerie: lays out the tables of Module:Menagerie/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Menagerie|<table>}}. The tables: missions, unlocks, boosts, ranks.
-- {{#invoke:Menagerie|omega}} draws the Omega Arcade Ball chance calculator.

local T = require('Module:GameTable')

-- Lumi is a currency: its coin, as the game draws it after a price, sits before
-- every Lumi figure, as a coin does before its count.
local LUMI = '[[File:Lumi Text Icon.png|link=Luminous Menagerie#Lumi|alt=Lumi]]'

-- The Omega calculator's panel.
local PANEL = 'margin:0.5em 0.75em;padding:6px 10px;border:1px solid var(--accent-1);border-radius:3px;' ..
    'background-color:var(--base-2)'

-- The Omega Arcade Ball calculator: the balls already found and the player's Drop
-- Rarity, and the chance a mob drops the next ball from the game's rule. The
-- fields start empty: no balls found and no extra Drop Rarity, the unlock's own 1 in N.
local OMEGA_BALLS, OMEGA_DROP = 'omegaBalls', 'omegaDropRarity'

local function numberBox(id, placeholder, step, least)
    return '<span class="gtc-field" id="gtc-field-' .. id .. '" data-calculator-type="number" ' ..
        'data-calculator-placeholder="' .. placeholder .. '" data-calculator-min="' .. least ..
        '" data-calculator-step="' .. step .. '" data-calculator-size="6" ' ..
        'style="font:inherit;font-weight:bold;color:inherit;background-color:var(--base-1);' ..
        'border:1px solid var(--contrast-3);border-radius:12px;padding:1px 4px 1px 8px;line-height:1.4"></span>'
end

local function omegaBox(frame)
    local chance = T.values('Menagerie', 'unlocks').omega_chance
    if not chance then return '' end
    local base
    for _, unlock in ipairs(T.rows('Menagerie', 'unlocks')) do
        if unlock.odds then base = unlock.odds end
    end
    if not base then return '' end
    local atZero = chance:gsub('L', '0')
    -- N in "1 in N" for the balls typed (none typed: none found), then with Drop Rarity dividing it.
    local balls = 'coalesce(atlevel(' .. OMEGA_BALLS .. ', 1 / (' .. chance .. ')), 1 / (' .. atZero .. '))'
    local mine = 'max(1, ' .. balls .. ' / coalesce(max(1, atlevel(' .. OMEGA_DROP .. ', L)), 1))'
    local shown = T.amount(base)
    -- The tooltip of a result names the rule it is worked from, so each note is plain text (never the
    -- amount's own markup): N in "1 in N" is the inverse of the chance's rule.
    local rule = (T.values('Menagerie', 'unlocks').omega_chance_note or ''):match('^1 / (.*)$') or ''
    local baseNote, mineNote = rule, rule .. ' / Drop Rarity'
    local out = { '<div class="gt-page-input" style="' .. PANEL .. '">',
        "<div>'''Omega Arcade Ball chance'''</div>",
        "<div>The unlock's chance is the '''base chance''', with no Omega Arcade Balls found yet and no Drop Rarity. " ..
        'A mob drops a ball when a random draw falls under your Drop Rarity times the base chance, so Drop Rarity ' ..
        'multiplies it: a Drop Rarity of 2 makes a ball twice as likely. Each ball already found makes the next ' ..
        'rarer. Type the balls you have found and your Drop Rarity to see the chance for the next one.</div>',
        "<div>'''Balls found''' " .. numberBox(OMEGA_BALLS, '0', '1', '0') ..
        " &nbsp; '''Your Drop Rarity''' " .. numberBox(OMEGA_DROP, '1', 'any', '1') .. '</div>',
        "<div>'''Base chance for the next ball:''' 1 in " ..
        '<span class="gtc-field" id="gtc-field-omegaBase" data-calculator-type="plain" data-calculator-formula="' ..
        mw.text.encode(balls) .. '" data-calculator-format="game" data-calculator-note="' .. mw.text.encode(baseNote) ..
        '">' .. shown .. '</span></div>',
        "<div>'''Your chance (base chance times Drop Rarity):''' 1 in " ..
        '<span class="gtc-field" id="gtc-field-omegaMine" data-calculator-type="plain" data-calculator-formula="' ..
        mw.text.encode(mine) .. '" data-calculator-format="game" data-calculator-note="' .. mw.text.encode(mineNote) ..
        '">' .. shown .. '</span></div>',
        "<div><small>The game's rule for the base chance: " ..
        mw.text.nowiki(T.values('Menagerie', 'unlocks').omega_chance_note or '') .. '.</small></div></div>' ..
        '[[Category:Pages using gadget GameCalculator]]' }
    return frame:preprocess(table.concat(out))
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
                ['$'] = {
                    kind = 'perLevel', field = 'requirement', before = '10<sup>', after = '</sup>',
                    -- A requirement in Gaming bits: the same amount as the game writes bits.
                    ['then'] = { { kind = 'perLevel', field = 'bitsRequirement', format = 'bits', before = ' (', after = ')' } },
                },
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
            under = { { kind = 'plain', field = 'capNote', small = true, italic = true } },
        },
        { kind = 'amount', head = 'Lumi Rank', id = 'rank', field = 'rank' },
        -- The editors' note on a boost (Data:Menagerie Notes, note=), a line under its text.
        { kind = 'note', head = 'Notes', id = 'note', role = 'long' },
        {
            kind = 'costs',
            head = 'Cost',
            card = 'chips',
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
    -- Each row's level box sits beside the boost text it drives.
    title = 'boost_text',
    columns = {
        { kind = 'amount', head = 'Rank', id = 'rank', field = 'rank' },
        { kind = 'amount', head = 'Shells to Next Rank', id = 'shells', field = 'shells' },
        { kind = 'amount', head = 'Shells to Reach', id = 'total_shells', field = 'total_shells' },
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

-- A side jellyfish's purchases and upgrades, as its screen lists them: a card each,
-- its level box driving the bonus a level and the cost lines.
layout.jelly_panels = {
    title = 'name',
    columns = {
        { kind = 'name', head = 'Name', id = 'name', field = 'name' },
        {
            kind = 'text',
            head = 'Effect',
            id = 'text',
            field = 'text',
            fill = {
                ['{'] = { kind = 'perLevel', field = 'bonus' },
                ['}'] = { kind = 'perLevel', field = 'bonus', form = 'multi' },
            },
        },
        { kind = 'amount', head = 'Max Level', id = 'max_level', field = 'max_level' },
        {
            kind = 'costs',
            head = 'Cost',
            card = 'chips',
            id = 'cost',
            formula = { field = 'cost_formula' },
            max = { field = 'max_level' },
            format = { field = 'cost_format' },
            unit = { field = 'cost_after' },
            today = { kind = 'choose', by = { field = 'cost_format' }, kinds = {
                -- Fifteen figures: seventeen write 1e35 as 9.9999999999999997e+34, which the coins split wrongly.
                coins = { kind = 'coins', field = 'first_cost', format = '%.15g' },
                game = { kind = 'amount', field = 'first_cost', after = { field = 'cost_after' } },
            } },
        },
    },
}

local p = T.subject('Menagerie', layout)
p.omega = omegaBox

-- How the Red Jellyfish re-reads the pages it keeps, from the code's numbers.
local ORDINALS = { 'first', 'second', 'third', 'fourth', 'fifth', 'sixth', 'seventh' }

local function redReread(jelly)
    if not jelly.reread_divisor then return nil end
    local tries = {}
    for at, chance in ipairs(jelly.reread_tries or {}) do
        tries[#tries + 1] = (ORDINALS[at] or tostring(at)) .. ' try ' .. T.chance(chance)
    end
    return table.concat({
        'While the Red Jellyfish is out it keeps one more day each day, and every Spelunking Page you read adds to a ' ..
        "total it keeps for that chapter (the totals on its panel). Those totals are not held in one stack, so they are " ..
        "not limited by a stack's cap, and can pass the most pages a single read can use (see " ..
        '[[Spelunking#Levels per Read|Levels per Read]]). The re-reading multiplier is the days kept to the power of ' ..
        T.amount(jelly.reread_power) .. ', rounded down, and at least 1.',
        'Using it needs at least one day kept. It then re-reads each chapter it holds a total for: the re-reading ' ..
        'multiplier (below) divided by ' .. T.amount(jelly.reread_divisor) .. ', rounded up after adding a random ' ..
        'amount from 0 to ' .. T.amount(jelly.reread_spread) .. ', and at most ' .. T.amount(jelly.reread_most) ..
        " times. Each re-read tries the chapter's bonuses from the last one back, and a try raises its bonus with " ..
        "the chance shown, but only if the chapter's total reaches that bonus's page requirement (the chapter's " ..
        'first bonus asks for none): ' .. table.concat(tries, ', ') .. '. The first bonus a try raises ends that re-read; it ' ..
        'gains the levels a read of that many pages gives, times the re-reading multiplier. Then the days kept start again at 0.',
    }, '\n\n')
end

-- {{#invoke:Menagerie|obol_bonuses}}: the bonuses obols list as text, which the Obol MISC
-- multiplier does not reach, comma-separated, for a note on the Silver Jellyfish's table.
function p.obol_bonuses()
    local names = {}
    for _, name in ipairs(T.values('Menagerie', 'unlocks').obol_bonuses_unmultiplied or {}) do
        names[#names + 1] = name
    end
    return table.concat(names, ', ')
end

-- The Jellyfish section: each side jellyfish in the game's order under its own
-- heading, with its picture, the unlock that lets it out, its screen's words,
-- its purchases or upgrades (jelly_panels), and its calculator where it has one.
function p.jellyfish(frame)
    local out = {}
    for _, jelly in ipairs(T.rows('Menagerie', 'jellies')) do
        local name = jelly.colour .. ' Jellyfish'
        out[#out + 1] = '=== ' .. name .. ' ==='
        local intro = '[[File:' .. jelly.picture_file .. '|48px|link=|' .. name .. ']] Opened by Unlock ' ..
            string.format('%d', jelly.unlock) .. ', at Lumi Rank ' .. string.format('%d', jelly.rank) .. '.'
        if jelly.words and jelly.words ~= '' then intro = intro .. " ''\"" .. jelly.words .. "\"''" end
        out[#out + 1] = intro
        local explained = redReread(jelly)
        if explained then out[#out + 1] = explained end
        if jelly.colour == 'Silver' then
            local stats = {}
            for _, stat in ipairs(T.values('Menagerie', 'unlocks').obol_stats or {}) do stats[#stats + 1] = stat end
            if #stats > 0 then
                out[#out + 1] = "The Obol MISC multiplier applies to every stat on an Obol other than Strength, " ..
                    "Agility, Wisdom and Luck: " .. table.concat(stats, ', ') .. '.'
            end
        end
        if #T.rows('Menagerie', 'jelly_panels', { jelly = jelly.colour }) > 0 then
            out[#out + 1] = p.jelly_panels(frame:newChild({ title = frame:getTitle(),
                args = { jelly = jelly.colour, caption = name } }))
        end
        if jelly.box_label and jelly.box_outputs then
            local outputs = {}
            for _, one in ipairs(jelly.box_outputs) do
                outputs[#outputs + 1] = { label = one[1], formula = one[2] }
            end
            out[#out + 1] = T.atLevel({ name = 'jelly' .. jelly.colour, label = jelly.box_label, min = 0,
                outputs = outputs })
        end
    end
    return frame:preprocess(table.concat(out, '\n\n'))
end

return p