-- Module:CapeVine: lays out the tables of Module:CapeVine/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- {{#invoke:CapeVine|capes}}  every cape the vine takes: its stats and bonuses as the cape
--                             holds them. A "Capes deposited" box over the table turns each
--                             into its value at the vine's multiplier (the bot's formula, from the
--                             game's rule), which also reads the page's inputs cvCompanion and
--                             cvGolden ({{GameCalculator}} on the article).
-- {{#invoke:CapeVine|value|<field>}}  one value of the rules row, for the article's own text:
--                             unlockMapName, companionName, companionBonus, companionLevelled,
--                             or a rule term as vine.<term> (vine.per, vine.plain, vine.goldenStart,
--                             vine.bundleVines, vine.levelBase, vine.levelStep).
-- {{#invoke:CapeVine|byHand}} the capes the vine does not take on its own, linked.
-- {{#invoke:CapeVine|note}}  the generated note where the game keeps only the last cape's stats.

local T = require('Module:GameTable')

local SUBJECT = 'CapeVine'
local rules = T.values(SUBJECT, 'values').rules[1]

-- A value at the vine's multiplier, by the capes deposited the box above the table holds.
local function scaled(head, field, after)
    return { kind = 'formula', head = head, id = field, field = field, after = after, times = rules.multiplier }
end

local layout = {}

layout.capes = {
    caption = 'Capes',
    at_level = {
        name = 'capeVine', label = 'Capes deposited', least = 0, page = true,
        outputs = { { 'Golden vine', rules.golden }, { 'Other vines', rules.other } },
        -- Until a count is typed, the box shows each multiplier in words.
        notes = { rules.goldenWords, rules.otherWords },
    },
    columns = {
        { kind = 'picture', head = 'Cape', id = 'picture', field = 'picture_file', size = 36,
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

-- The capes the vine does not take on its own when found, linked.
function p.byHand()
    local out = {}
    for _, cape in ipairs(T.rows(SUBJECT, 'capes')) do
        if not cape.auto_deposit then out[#out + 1] = '[[' .. cape.display_name .. ']]' end
    end
    return mw.text.listToText(out)
end

-- One of the rules row's values, for the page's own text: a field ('companionName'), or a
-- rule term under 'vine.' ('vine.per').
function p.value(frame)
    local held = rules
    for step in mw.text.gsplit(mw.text.trim(frame.args[1] or ''), '.', true) do
        held = type(held) == 'table' and held[step] or nil
    end
    if held == nil then error('CapeVine: no value ' .. (frame.args[1] or ''), 0) end
    return tostring(held)
end

-- The generated note where the game's code keeps only the last deposited cape's stats; nothing
-- once every cape's add up.
function p.note()
    return rules.lastOnlyNote or ''
end

return p
