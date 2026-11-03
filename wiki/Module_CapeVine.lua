-- Module:CapeVine: lays out the tables of Module:CapeVine/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- {{#invoke:CapeVine|value|<field>}}  one value of the rules row, for the article's own text:
--                             unlockMapName, companionName, companionBonus, companionLevelled,
--                             or a rule term as vine.<term> (vine.per, vine.plain, vine.goldenStart,
--                             vine.bundleVines, vine.levelBase, vine.levelStep).
-- {{#invoke:CapeVine|byHand}} the capes the vine does not take on its own, linked.
-- {{#invoke:CapeVine|capes}}  the calculator (capes deposited, Catherine, golden vine)
--                             over a table of every cape the vine takes: each stat and
--                             bonus as the cape holds it, and under it at the multiplier.

local T = require('Module:GameTable')

local p = {}

local SUBJECT = 'CapeVine'
local STATS = {
    { 'weaponPower', 'Weapon Power' }, { 'strength', 'STR' }, { 'agility', 'AGI' },
    { 'wisdom', 'WIS' }, { 'luck', 'LUK' }, { 'defence', 'Defence' },
}

local values = T.values(SUBJECT, 'values')

local function rules()
    return values.rules[1]
end

local function capes()
    return values.capes
end

-- The capes the vine does not take on its own when found, linked.
function p.byHand()
    local out = {}
    for _, cape in ipairs(capes()) do
        if not cape.autoDeposit then out[#out + 1] = '[[' .. cape.displayName .. ']]' end
    end
    return mw.text.listToText(out)
end

-- One of the rules row's values, for the page's own text: a field ('companionName'), or a
-- rule term under 'vine.' ('vine.per').
function p.value(frame)
    local held = rules()
    for step in mw.text.gsplit(mw.text.trim(frame.args[1] or ''), '.', true) do
        held = type(held) == 'table' and held[step] or nil
    end
    if held == nil then
        return '<strong class="error">CapeVine: no value ' .. mw.text.nowiki(frame.args[1] or '') .. '</strong>'
    end
    return tostring(held)
end

local FIELD = 'font:inherit;font-weight:bold;color:inherit;background-color:var(--base-1);' ..
    'border:1px solid var(--contrast-3);border-radius:12px;padding:1px 4px 1px 8px;line-height:1.4'

local function numberBox(id, label, max)
    return "<span class=\"gt-level\" style=\"margin-right:1em\">'''" .. label .. "''' <span class=\"gtc-field\" id=\"gtc-field-" ..
        id .. '" data-calculator-type="number" data-calculator-min="0" data-calculator-max="' .. max ..
        '" data-calculator-size="4" style="' .. FIELD .. '">0</span></span>'
end

local function checkBox(id, label, value)
    return '<span class="gt-level" style="margin-right:1em;white-space:nowrap"><span class="gtc-field" id="gtc-field-' ..
        id .. '" data-calculator-type="checkbox" data-calculator-value="' .. value .. "\"></span> '''" .. label .. "'''</span>"
end

-- The vine's multiplier in the gadget's language, over the page's inputs.
local function multiplier(r)
    return '(1 + (cvCapes + max(cvCompanion, cvCompanionLevelled)) / ' .. r.vine.per .. ') * ifzero(cvGolden, ' ..
        r.vine.plain .. ', 1)'
end

local function inputs(r, count)
    return table.concat({
        '<div class="gt-page-input" style="margin:0.5em 0;line-height:2">',
        numberBox('cvCapes', 'Capes deposited', count),
        checkBox('cvCompanion', r.companionName, r.companionBonus),
        checkBox('cvCompanionLevelled', r.companionName .. ' levelled', r.companionLevelled),
        checkBox('cvGolden', 'Golden vine', 1),
        "<br><span class=\"gt-level\">'''Multiplier:''' " ..
            T.formulaField({ id = 'cvMulti', formula = multiplier(r) }) .. '&times;</span>',
        '</div>[[Category:Pages using gadget GameCalculator]]',
    })
end

-- A value as the cape holds it, and under it at the vine's multiplier.
local function scaled(id, value, formula, after)
    if not value or value == 0 then return '&ndash;' end
    return T.amount(value) .. (after or '') .. '<br><b>' ..
        T.formulaField({ id = id, formula = value .. ' * ' .. formula, shown = '' }) .. (after or '') .. '</b>'
end

-- The words after a bonus's value: a percent sign joins the number, other words stand apart.
local function words(text)
    local said = mw.text.trim(text)
    return said:sub(1, 1) == '%' and said or (' ' .. said)
end

function p.capes(frame)
    local r, rows = rules(), capes()
    local multi = multiplier(r)
    local out = {
        -- One container computing on load: the inputs and every cell reading them.
        '<div class="gtc-container" data-calculator-refresh-on-load="true">',
        inputs(r, #rows),
        '{| class="wikitable sortable gt-cape-vine" style="text-align:center"',
        '! Cape',
    }
    for _, stat in ipairs(STATS) do out[#out + 1] = '! ' .. stat[2] end
    out[#out + 1] = '! Bonuses'
    for at, cape in ipairs(rows) do
        out[#out + 1] = '|-'
        out[#out + 1] = '| style="text-align:left" | [[File:' .. cape.displayName .. '.png|36px|link=' .. cape.displayName ..
            ']] [[' .. cape.displayName .. ']]'
        for _, stat in ipairs(STATS) do
            out[#out + 1] = '| ' .. scaled('cv' .. at .. stat[1], cape[stat[1]], multi)
        end
        local bonuses = {}
        for slot, bonus in ipairs(cape.bonuses or {}) do
            bonuses[#bonuses + 1] = scaled('cv' .. at .. 'b' .. slot, bonus.value, multi, words(bonus.words))
        end
        out[#out + 1] = '| style="text-align:left" | ' .. (#bonuses > 0 and table.concat(bonuses, '<br>') or '&ndash;')
    end
    out[#out + 1] = '|}'
    out[#out + 1] = '</div>'
    return frame:preprocess(table.concat(out, '\n'))
end

return p
