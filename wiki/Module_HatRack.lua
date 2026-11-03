-- Module:HatRack: lays out the tables of Module:HatRack/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- {{#invoke:HatRack|hats}}   every hat the rack takes: its stats and bonuses as the hat holds
--                            them. A "Hats deposited" box over the table turns each into its
--                            value at the rack's multiplier; the multiplier also reads the page's
--                            checkboxes hrCompanion, hrCompanionLevelled, hrEvent, hrOpponent and
--                            hrSushi ({{GameCalculator|type=checkbox}} on the article).
-- {{#invoke:HatRack|value|<field>}}  one value of the rules row, for the article's own text:
--                            unlockMapName, companionName, companionBonus, companionLevelled,
--                            eventUpgradeName, opponentName, opponentBonus, sushiName, sushiBonus,
--                            or a rule term as rack.<term> (rack.per, rack.eventTimes).
-- {{#invoke:HatRack|count}}  how many hats the rack takes.

local T = require('Module:GameTable')

local SUBJECT = 'HatRack'
local rules = T.values(SUBJECT, 'values').rules[1]
local rack = rules.rack

-- The checkboxes that add to the count, as one sum.
local TICKED = 'max(hrCompanion, hrCompanionLevelled) + hrEvent + hrOpponent + hrSushi'

-- The hats deposited, `count` the box: an empty box counts 0 once a checkbox is ticked, and
-- nothing set at all leaves it unset (0/0), so the cells keep the hats' own values.
local function deposited(count)
    return 'coalesce(' .. count .. ', ifzero(hrCompanion + hrCompanionLevelled + hrEvent + hrOpponent + hrSushi, 0/0, 0))'
end

-- The rack's multiplier in the gadget's language, `count` the hats deposited.
local function multiplier(count)
    return '(1 + (' .. deposited(count) .. ' + ' .. TICKED .. ') / ' .. rack.per .. ')'
end

-- The multiplier as a reader reads it: shown until anything is set, and on hover after.
local IN_WORDS = '1 + {' .. 1 / rack.per .. ' per hat}'

-- The multiplier, a page field of its own: a box output (atlevel) is unset while the box is
-- empty, and this one also answers the checkboxes alone.
local MULTIPLIER = "'''Multiplier:''' <span class=\"gtc-field\" id=\"gtc-field-hrMultiplier\" data-calculator-type=\"plain\"" ..
    ' data-calculator-formula="' .. mw.text.encode(multiplier('athatRack')) .. '" data-calculator-format="game"' ..
    ' data-calculator-note="' .. mw.text.encode(IN_WORDS) .. '">' .. mw.text.nowiki(IN_WORDS) .. '</span>'

-- A value at the rack's multiplier, by the hats deposited the box above the table holds.
local function scaled(head, field, after)
    return { kind = 'formula', head = head, id = field, field = field, after = after,
        formula = '{' .. field .. '} * ' .. multiplier('{box}') }
end

local layout = {}

layout.hats = {
    caption = 'Hats',
    at_level = {
        name = 'hatRack', label = 'Hats deposited', least = 0, page = true,
        outputs = {},
        intro = MULTIPLIER,
        hint = 'Until a box is ticked or a number typed, each cell shows the hat\'s own value.',
    },
    columns = {
        { kind = 'picture', head = 'Hat', id = 'picture', field = 'picture_file', size = 36,
            ['then'] = { { kind = 'link', field = 'display_name', before = ' ' } } },
        scaled('Weapon Power', 'weapon_power'),
        scaled('STR', 'strength'),
        scaled('AGI', 'agility'),
        scaled('WIS', 'wisdom'),
        scaled('LUK', 'luck'),
        scaled('Defence', 'defence'),
        scaled('Bonus', 'bonus1_value', { field = 'bonus1_words' }),
        scaled('Second Bonus', 'bonus2_value', { field = 'bonus2_words' }),
    },
}

local p = T.subject(SUBJECT, layout)

-- How many hats the rack takes.
function p.count()
    return tostring(#T.rows(SUBJECT, 'hats'))
end

-- One of the rules row's values, for the page's own text: a field ('companionName'), or a
-- rule term under 'rack.' ('rack.per').
function p.value(frame)
    local held = rules
    for step in mw.text.gsplit(mw.text.trim(frame.args[1] or ''), '.', true) do
        held = type(held) == 'table' and held[step] or nil
    end
    if held == nil then
        return '<strong class="error">HatRack: no value ' .. mw.text.nowiki(frame.args[1] or '') .. '</strong>'
    end
    return tostring(held)
end

return p
