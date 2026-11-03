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
--                             into its value at the vine's multiplier; the multiplier also reads
--                             the page's checkboxes cvCompanion, cvCompanionLevelled and cvGolden
--                             ({{GameCalculator|type=checkbox}} on the article).
-- {{#invoke:CapeVine|value|<field>}}  one value of the rules row, for the article's own text:
--                             unlockMapName, companionName, companionBonus, companionLevelled,
--                             or a rule term as vine.<term> (vine.per, vine.plain, vine.goldenStart,
--                             vine.bundleVines, vine.levelBase, vine.levelStep).
-- {{#invoke:CapeVine|byHand}} the capes the vine does not take on its own, linked.

local T = require('Module:GameTable')

local SUBJECT = 'CapeVine'
local rules = T.values(SUBJECT, 'values').rules[1]
local vine = rules.vine

-- The vine's multiplier in the gadget's language, `count` the capes deposited: the page's
-- checkboxes add the companion's bonus and choose a golden vine's whole multiplier.
local function multiplier(count)
    return '(1 + (' .. count .. ' + max(cvCompanion, cvCompanionLevelled)) / ' .. vine.per ..
        ') * ifzero(cvGolden, ' .. vine.plain .. ', 1)'
end

-- A value at the vine's multiplier, by the capes deposited the box above the table holds.
local function scaled(head, field, after)
    return { kind = 'formula', head = head, id = field, field = field, after = after,
        formula = '{' .. field .. '} * ' .. multiplier('{box}') }
end

local layout = {}

layout.capes = {
    caption = 'Capes',
    at_level = {
        name = 'capeVine', label = 'Capes deposited', least = 0, page = true,
        outputs = { { 'Multiplier', multiplier('L') } },
        hint = 'Until a number is typed, each cell shows the cape\'s own value.',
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
    if held == nil then
        return '<strong class="error">CapeVine: no value ' .. mw.text.nowiki(frame.args[1] or '') .. '</strong>'
    end
    return tostring(held)
end

return p
