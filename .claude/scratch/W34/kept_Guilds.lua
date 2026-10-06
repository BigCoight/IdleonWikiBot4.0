-- Draws the guild bonuses' calculator boxes from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Guilds/data.json and is written by the bot from the
-- game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own facts live on
-- Data:Guilds Notes (see Template:TableNote).
--
-- The bonuses' summary, the tasks and the Giftbox are declared on the data page
-- and drawn by Module:GameTable (#invoke:GameTable|table|Guilds|<table>). This
-- stays here, being no table rows:
-- p.bonuses   every guild bonus as a {{guildbonus}} box (its calculator);
--             raw=1 returns the calls unexpanded. The box's form is the name of
--             a calculator function in MediaWiki:Common.js; the game's own
--             function is drawn, and a bonus the game computes another way
--             (Bonus GP for small guilds, form=special1) keeps the wiki's.

local data = mw.loadJsonData('Module:Guilds/data.json')
local T = require('Module:GameTable')

local p = {}

local function figure(value)
    return value and string.format('%.10g', value) or ''
end

-- The box's parameters, in the order the calls write them. A TableNote argument
-- named after one replaces it.
local PARAMS = { 'name', 'bonus', 'X1', 'X2', 'form', 'mlvl', 'gbR', 'gbRLvl', 'baseC', 'incC' }

function p.bonuses(frame)
    local notes = T.notes('Data:Guilds Notes')
    local out = {}
    for _, one in ipairs(data.bonuses) do
        local values = {
            -- The box fills { with its calculated value; the game writes some of
            -- these values as }, which the box would show as it stands.
            name = one.name, bonus = (one.text:gsub('}', '{')), X1 = figure(one.x1), X2 = figure(one.x2), form = one.form or '',
            mlvl = figure(one.maxLevel), gbR = one.needs, gbRLvl = one.needs and figure(one.needsLevel) or nil,
            baseC = figure(one.baseCost), incC = figure(one.costIncrease),
        }
        local note = notes.get('bonuses', one.name) or {}
        local call = { '{{guildbonus' }
        for _, param in ipairs(PARAMS) do
            local value = (note[param] and note[param] ~= '') and note[param] or values[param]
            if value then call[#call + 1] = param .. '=' .. value end
        end
        out[#out + 1] = table.concat(call, '\n|') .. '\n}}'
    end
    for _, line in ipairs(notes.problems('bonuses')) do out[#out + 1] = line end
    local text = table.concat(out, '\n')
    if frame.args.raw == '1' then return text end
    return frame:preprocess(text)
end

return p