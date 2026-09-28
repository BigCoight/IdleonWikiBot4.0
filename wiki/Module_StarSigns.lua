-- Draws the star signs from the data IdleonWikiBot publishes.
--
-- The data lives at Module:StarSigns/data.json and is written by the bot from
-- the game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own facts live on
-- Data:Star Signs Notes (see Template:TableNote); a sign's place on its chart
-- (the # column) and the notes are among them.
--
-- p.signs   one chart's signs (chart=Chronus, Hydron or Seraph) as
--           {{Starsigns/row}} calls, in the game's order; raw=1 returns the calls
--           unexpanded. The table itself is opened by {{Starsigns/head}}.

local data = mw.loadJsonData('Module:StarSigns/data.json')
local T = require('Module:GameTable')

local p = {}

-- Each chart's signs, as the game's positions: the charts hold 34, 30 and 30.
local CHARTS = { Chronus = { 0, 33 }, Hydron = { 34, 63 }, Seraph = { 64, 93 } }

function p.signs(frame)
    local range = CHARTS[frame.args.chart or '']
    if not range then
        return '<span class="error">Module:StarSigns: chart=' .. mw.text.nowiki(tostring(frame.args.chart)) ..
            ' is not a star chart</span>'
    end
    local notes = T.notes('Data:Star Signs Notes')
    local out = {}
    for _, one in ipairs(data.signs) do
        if one.index >= range[1] and one.index <= range[2] then
            local note = notes.get('signs', one.name) or {}
            local function given(position, value)
                local noted = note[tostring(position)]
                return (noted and noted ~= '') and noted or value
            end
            out[#out + 1] = '{{Starsigns/row|' .. given(1, '') .. '|' .. given(2, one.name) .. '|' ..
                given(3, T.text(one.bonus)) .. '|' .. given(4, string.format('%.0f', one.cost)) .. '|' .. given(5, '') .. '}}'
        end
    end
    -- The three charts read one notes table: a note on another chart's sign is
    -- not a stray here.
    for _, one in ipairs(data.signs) do notes.get('signs', one.name) end
    for _, line in ipairs(notes.problems('signs')) do out[#out + 1] = line end
    local text = table.concat(out, '\n')
    if frame.args.raw == '1' then return text end
    return frame:preprocess(text)
end

return p
