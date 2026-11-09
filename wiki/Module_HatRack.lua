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
--                            value at the rack's multiplier (the bot's formula, from the game's
--                            rule), which also reads the page's inputs hrCompanion, hrEvent,
--                            hrOpponent and hrSushi ({{GameCalculator}} on the article).
-- {{#invoke:HatRack|value|<field>}}  one value of the rules row, for the article's own text:
--                            unlockMapName, companionName, companionBonus, companionLevelled,
--                            eventUpgradeName, opponentName, opponentBonus, sushiName, sushiBonus,
--                            or a rule term as rack.<term> (rack.per, rack.eventTimes).
-- {{#invoke:HatRack|count}}  how many hats the rack takes.

local T = require('Module:GameTable')

local SUBJECT = 'HatRack'
local rules = T.values(SUBJECT, 'values').rules[1]

-- A value at the rack's multiplier, by the hats deposited the box above the table holds.
local function scaled(head, field, after)
    return { kind = 'formula', head = head, id = field, field = field, after = after, times = rules.multiplier }
end

local layout = {}

layout.hats = {
    caption = 'Hats',
    at_level = {
        name = 'hatRack', label = 'Hats deposited', least = 0, page = true,
        outputs = { { 'Multiplier', rules.multiplier } },
        -- Until a count is typed, the box shows the multiplier in words.
        notes = { rules.multiplierWords },
    },
    columns = {
        { kind = 'item', head = 'Hat', id = 'hat', field = 'item' },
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
    if held == nil then error('HatRack: no value ' .. (frame.args[1] or ''), 0) end
    return tostring(held)
end

return p
